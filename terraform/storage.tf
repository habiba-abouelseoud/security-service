variable "project_id" {
  type = string
}

resource "google_storage_bucket" "user_exports" {
  name                        = "${var.project_id}-user-exports"
  location                    = "EU"
  uniform_bucket_level_access = false
}

resource "google_storage_bucket_iam_member" "exports_reader" {
  bucket = google_storage_bucket.user_exports.name
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}
