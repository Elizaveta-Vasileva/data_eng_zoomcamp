variable "project" {
  type = string
}

variable "region" {
  type    = string
  default = "europe-west1"
}

variable "location" {
  type    = string
  default = "EU"
}

variable "bq_dataset_name" {
  type = string
}

variable "gcs_bucket_name" {
  type = string
}

variable "gcs_storage_class" {
  type    = string
  default = "STANDARD"
}