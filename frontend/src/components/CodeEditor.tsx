import { useEffect, useRef } from 'react'
import Editor, { OnMount, OnChange } from '@monaco-editor/react'
import type { editor, MarkerSeverity } from 'monaco-editor'

interface IMarker {
  severity: typeof MarkerSeverity[keyof typeof MarkerSeverity]
  message: string
}

interface CodeEditorProps {
  value: string
  onChange: (value: string) => void
  onKeyDown?: (key: string, code: string) => void
  onCursorChange?: (line: number, column: number) => void
  onContentChange?: (text: string, removedLength: number, startLine: number, startColumn: number) => void
  onSyntaxChange?: (valid: boolean, errors: string[]) => void
  disabled?: boolean
}

export function CodeEditor({
  value,
  onChange,
  onKeyDown,
  onCursorChange,
  onContentChange,
  onSyntaxChange,
  disabled = false,
}: CodeEditorProps) {
  const editorRef = useRef<editor.IStandaloneCodeEditor | null>(null)
  const syntaxCheckTimeoutRef = useRef<number | null>(null)

  const handleEditorMount: OnMount = (editor, monaco) => {
    editorRef.current = editor

    // Keystroke tracking
    if (onKeyDown) {
      editor.onKeyDown((e) => {
        onKeyDown(e.browserEvent.key, e.browserEvent.code)
      })
    }

    // Cursor position tracking
    if (onCursorChange) {
      editor.onDidChangeCursorPosition((e) => {
        onCursorChange(e.position.lineNumber, e.position.column)
      })
    }

    // Content change tracking with details
    if (onContentChange) {
      editor.onDidChangeModelContent((e) => {
        for (const change of e.changes) {
          const text = change.text
          const removedLength = change.rangeLength
          const startLine = change.range.startLineNumber
          const startColumn = change.range.startColumn
          onContentChange(text, removedLength, startLine, startColumn)
        }
      })
    }

    // Syntax checking
    if (onSyntaxChange) {
      editor.onDidChangeModelContent(() => {
        if (syntaxCheckTimeoutRef.current) {
          clearTimeout(syntaxCheckTimeoutRef.current)
        }

        syntaxCheckTimeoutRef.current = window.setTimeout(() => {
          const model = editor.getModel()
          if (model) {
            const markers = monaco.editor.getModelMarkers({ resource: model.uri })
            const errors = markers
              .filter((m: IMarker) => m.severity === monaco.MarkerSeverity.Error)
              .map((m: IMarker) => m.message)
            onSyntaxChange(errors.length === 0, errors)
          }
        }, 500)
      })
    }

    editor.focus()
  }

  const handleChange: OnChange = (newValue) => {
    if (newValue !== undefined) {
      onChange(newValue)
    }
  }

  useEffect(() => {
    if (editorRef.current) {
      editorRef.current.updateOptions({ readOnly: disabled })
    }
  }, [disabled])

  return (
    <Editor
      height="100%"
      defaultLanguage="python"
      theme="vs-dark"
      value={value}
      onChange={handleChange}
      onMount={handleEditorMount}
      options={{
        minimap: { enabled: false },
        fontSize: 14,
        lineNumbers: 'on',
        scrollBeyondLastLine: false,
        automaticLayout: true,
        tabSize: 4,
        insertSpaces: true,
        wordWrap: 'on',
        readOnly: disabled,
      }}
    />
  )
}

