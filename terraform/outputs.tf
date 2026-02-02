output "lambda_arn" {
  description = "ARN of the Lambda function"
  value       = aws_lambda_function.ipo_monitor.arn
}

output "lambda_function_name" {
  description = "Name of the Lambda function"
  value       = aws_lambda_function.ipo_monitor.function_name
}

output "eventbridge_rule_arn" {
  description = "ARN of the EventBridge rule"
  value       = aws_cloudwatch_event_rule.daily_trigger.arn
}
