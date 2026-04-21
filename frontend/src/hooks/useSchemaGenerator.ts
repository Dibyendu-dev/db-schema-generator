/**
 * Custom Hook: useSchemaGenerator
 * Manages schema generation logic and state
 */

import { useState, useCallback } from "react";
import { apiService } from "@/services/api";
import type {
  SchemaGeneratorResponse,
  LoadingState,
} from "@/types";

interface UseSchemaGeneratorReturn {
  input: string;
  schema: string;
  feedback: string;
  score: number | null;
  loading: LoadingState;
  setInput: (value: string) => void;
  generateSchema: () => Promise<void>;
  reset: () => void;
}

export function useSchemaGenerator(): UseSchemaGeneratorReturn {
  const [input, setInput] = useState("");
  const [schema, setSchema] = useState("");
  const [feedback, setFeedback] = useState("");
  const [score, setScore] = useState<number | null>(null);
  const [loading, setLoading] = useState<LoadingState>({
    isLoading: false,
    error: null,
  });

  const generateSchema = useCallback(async () => {
    if (!input.trim()) {
      setLoading({ isLoading: false, error: "Please enter a description" });
      return;
    }

    setLoading({ isLoading: true, error: null });

    try {
      const response: SchemaGeneratorResponse = await apiService.generateSchema(
        { input }
      );

      setSchema(response.schema);
      setFeedback(response.feedback);
      setScore(response.score);
      setLoading({ isLoading: false, error: null });
    } catch (error) {
      const errorMessage =
        error instanceof Error ? error.message : "Failed to generate schema";
      setLoading({ isLoading: false, error: errorMessage });
    }
  }, [input]);

  const reset = useCallback(() => {
    setInput("");
    setSchema("");
    setFeedback("");
    setScore(null);
    setLoading({ isLoading: false, error: null });
  }, []);

  return {
    input,
    schema,
    feedback,
    score,
    loading,
    setInput,
    generateSchema,
    reset,
  };
}
