variable "prefix" {
  type        = string
  description = "Prefix used for all resources."
}

variable "location" {
  type        = string
  description = "Azure region for deployment."
  default     = "eastus"
}
