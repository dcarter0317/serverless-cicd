variable "region" {
  description = "AWS region"
  default     = "us-east-2"
}

variable "lambda-function-name" {
  description = "Name of lambda function"
  default     = "serverless-devops-lambda"
}

variable "lambda-function-handler" {
  description = "lambda handler"
  default     = "app.lambda_handler"
}

variable "runtime" {
  description = "Runtime for lambda"
  default     = "python3.13"
}
