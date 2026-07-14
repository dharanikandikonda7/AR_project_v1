from supabase import create_client, Client
from app.core.config import settings


class SupabaseStorageService:
    def __init__(self):
        self.client: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        self._ensure_buckets()

    def _ensure_buckets(self):
        """Create required buckets if they don't exist."""
        required_buckets = [
            settings.SUPABASE_STORAGE_BUCKET_IMAGES,
            settings.SUPABASE_STORAGE_BUCKET_VIDEOS,
        ]
        for bucket in required_buckets:
            try:
                self.client.storage.get_bucket(bucket)
            except Exception:
                try:
                    self.client.storage.create_bucket(bucket, options={"public": True})
                    print(f"[Storage] Created bucket: {bucket}")
                except Exception as e:
                    print(f"[Storage] Could not create bucket {bucket}: {e}")

    def generate_signed_upload_url(self, bucket: str, path: str) -> str:
        """
        Returns a signed upload URL string.
        The supabase-py SDK returns a dict with key 'signed_url'.
        """
        res = self.client.storage.from_(bucket).create_signed_upload_url(path)
        # SDK v2.x returns dict with 'signed_url' (snake_case)
        url = res.get("signed_url") or res.get("signedUrl") or res.get("signedURL")
        if not url:
            raise ValueError(f"Could not extract signed URL from storage response: {res}")
        return url

    def generate_signed_read_url(self, bucket: str, path: str, expires_in: int = 3600) -> str:
        """
        Returns a signed read URL string for a private bucket.
        """
        try:
            res = self.client.storage.from_(bucket).create_signed_url(path, expires_in)
            url = res.get("signed_url") or res.get("signedUrl") or res.get("signedURL")
            if not url:
                raise ValueError(f"Could not extract signed read URL from response: {res}")
            return url
        except Exception as e:
            # If the object doesn't exist or other error, fallback to public URL format 
            return self.get_public_url(bucket, path)

    def get_public_url(self, bucket: str, path: str) -> str:
        return self.client.storage.from_(bucket).get_public_url(path)


storage_service = SupabaseStorageService()
