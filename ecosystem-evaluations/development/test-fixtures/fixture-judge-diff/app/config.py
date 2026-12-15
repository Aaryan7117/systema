"""Synthetic config module with intentional security blockers for eng-judge."""

STRIPE_SECRET_KEY = "sk_live_FAKE_SYNTHETIC_KEY_DO_NOT_USE_998877"
CORS_ALLOW_ORIGINS = ["*"]
CORS_ALLOW_CREDENTIALS = True
