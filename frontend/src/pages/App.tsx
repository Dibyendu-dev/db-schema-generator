/**
 * App Component
 * Main page that orchestrates the schema generator
 */

import { useSchemaGenerator } from "@/hooks/useSchemaGenerator";
import { InputForm } from "@/components/InputForm";
import { SchemaDisplay } from "@/components/SchemaDisplay";
import { FeedbackDisplay } from "@/components/FeedbackDisplay";

export default function App() {
  const {
    input,
    schema,
    feedback,
    score,
    loading,
    setInput,
    generateSchema,
    reset,
  } = useSchemaGenerator();

  const handleCopySchema = () => {
    if (schema) {
      navigator.clipboard.writeText(schema);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 p-6">
      <div className="max-w-4xl mx-auto grid gap-6">
        {/* Header */}
        <div className="text-center mb-4">
          <h1 className="text-3xl font-bold text-gray-900">
            Database Schema Generator
          </h1>
          <p className="text-gray-600 mt-2">
            AI-powered schema generation with intelligent reviews
          </p>
        </div>

        {/* Input Form */}
        <InputForm
          value={input}
          onChange={setInput}
          onSubmit={generateSchema}
          isLoading={loading.isLoading}
          error={loading.error}
        />

        {/* Schema Display */}
        {schema && (
          <SchemaDisplay schema={schema} onCopy={handleCopySchema} />
        )}

        {/* Feedback Display */}
        {feedback && <FeedbackDisplay feedback={feedback} score={score} />}

        {/* Reset Button */}
        {(schema || feedback) && (
          <button
            onClick={reset}
            className="w-full py-2 px-4 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 transition"
          >
            Clear All
          </button>
        )}
      </div>
    </div>
  );
}
