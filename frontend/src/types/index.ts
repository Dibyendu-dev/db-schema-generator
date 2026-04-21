/**
 * Type definitions for the Schema Generator application
 */

export interface SchemaGeneratorRequest {
  input: string;
}

export interface SchemaGeneratorResponse {
  schema: string;
  feedback: string;
  score: number;
}

export interface ReviewResult {
  issues: string[];
  suggestions: string[];
  score: number;
}

export interface LoadingState {
  isLoading: boolean;
  error: string | null;
}
