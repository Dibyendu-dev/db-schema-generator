/**
 * SchemaDisplay Component
 * Displays the generated SQL schema
 */

import React from "react";
import { Card, CardContent } from "@/components/ui/card";
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";

interface SchemaDisplayProps {
  schema: string;
  onCopy?: () => void;
}

export const SchemaDisplay: React.FC<SchemaDisplayProps> = ({
  schema,
  onCopy,
}) => {
  if (!schema) return null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <Card className="rounded-2xl shadow-lg">
        <CardContent className="p-4 grid gap-3">
          <div className="flex justify-between items-center">
            <h2 className="font-semibold text-lg">Generated Schema</h2>
            {onCopy && (
              <Button
                variant="outline"
                size="sm"
                onClick={onCopy}
                className="text-xs"
              >
                Copy
              </Button>
            )}
          </div>
          <pre className="text-sm overflow-auto bg-gray-50 p-3 rounded border border-gray-200 max-h-96">
            {schema}
          </pre>
        </CardContent>
      </Card>
    </motion.div>
  );
};
