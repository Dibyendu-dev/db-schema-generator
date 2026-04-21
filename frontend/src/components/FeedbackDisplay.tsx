/**
 * FeedbackDisplay Component
 * Displays feedback and score from reviewers
 */

import React from "react";
import { Card, CardContent } from "@/components/ui/card";
import { motion } from "framer-motion";

interface FeedbackDisplayProps {
  feedback: string;
  score: number | null;
}

export const FeedbackDisplay: React.FC<FeedbackDisplayProps> = ({
  feedback,
  score,
}) => {
  if (!feedback && !score) return null;

  const getScoreColor = (score: number | null) => {
    if (!score) return "text-gray-600";
    if (score >= 8) return "text-green-600";
    if (score >= 6) return "text-yellow-600";
    return "text-red-600";
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <Card className="rounded-2xl shadow-lg border-l-4 border-l-blue-500">
        <CardContent className="p-4 grid gap-4">
          <h2 className="font-semibold text-lg">Review Feedback</h2>

          {feedback && (
            <div>
              <h3 className="text-sm font-medium text-gray-700 mb-2">
                Suggestions
              </h3>
              <p className="text-sm text-gray-600 whitespace-pre-wrap">
                {feedback}
              </p>
            </div>
          )}

          {score !== null && (
            <div className="pt-2 border-t">
              <div className="flex justify-between items-center">
                <span className="text-sm font-medium text-gray-700">
                  Quality Score
                </span>
                <span
                  className={`text-2xl font-bold ${getScoreColor(score)}`}
                >
                  {score.toFixed(1)} / 10
                </span>
              </div>
              <div className="mt-2 w-full bg-gray-200 rounded-full h-2">
                <div
                  className="bg-blue-500 h-2 rounded-full transition-all"
                  style={{ width: `${(score / 10) * 100}%` }}
                />
              </div>
            </div>
          )}
        </CardContent>
      </Card>
    </motion.div>
  );
};
