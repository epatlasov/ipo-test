variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "to_email" {
  description = "Email address to send alerts to"
  type        = string
}

variable "from_email" {
  description = "Email address to send alerts from (must be verified in SES)"
  type        = string
}
`