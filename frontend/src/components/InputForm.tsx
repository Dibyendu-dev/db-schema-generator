/**
 * InputForm Component
 * Handles user input for schema generation
 */

import React from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";

interface InputFormProps {
  value: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
  isLoading: boolean;
  error?: string | null;
}

export const InputForm: React.FC<InputFormProps> = ({
  value,
  onChange,
  onSubmit,
  isLoading,
  error,
}) => {
  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.ctrlKey && e.key === "Enter") {
      onSubmit();
    }
  };

  return (
    <Card className="rounded-2xl shadow-lg">
      <CardContent className="p-4 grid gap-4">
        <div>
          <h1 className="text-xl font-bold">AI Schema Orchestrator</h1>
          <p className="text-sm text-gray-600 mt-1">
            Describe your system to generate an optimized database schema
          </p>
        </div>

        <Textarea
          placeholder="Describe your system (e.g., 'An e-commerce platform with users, products, orders, and payments')"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyDown={handleKeyDown}
          className="min-h-32"
          disabled={isLoading}
        />

        {error && <div className="text-red-500 text-sm">{error}</div>}

        <Button onClick={onSubmit} disabled={isLoading} className="w-full">
          {isLoading ? "Generating Schema..." : "Generate Schema"}
        </Button>
      </CardContent>
    </Card>
  );
};
