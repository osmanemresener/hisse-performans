"""Authorize the sender with Google and obtain a refresh token for GitHub Actions."""
import argparse
import os
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow

GMAIL_SEND = "https://www.googleapis.com/auth/gmail.send"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client_json", type=Path, help="Google Cloud Desktop OAuth client JSON")
    parser.add_argument("token_output", type=Path, help="Path outside this repository for the token")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    if any(path.resolve().is_relative_to(root) for path in (args.client_json, args.token_output)):
        parser.error("Keep the OAuth client JSON and refresh token outside the repository.")
    if args.token_output.exists() or not args.token_output.parent.is_dir():
        parser.error("The output must be a new file in an existing directory.")
    flow = InstalledAppFlow.from_client_secrets_file(
        str(args.client_json), [GMAIL_SEND], autogenerate_code_verifier=True
    )
    credentials = flow.run_local_server(
        host="127.0.0.1", port=0, access_type="offline", prompt="consent"
    )
    if not credentials.refresh_token:
        raise SystemExit("Google did not return a refresh token.")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    with os.fdopen(os.open(args.token_output, flags, 0o600), "w", encoding="utf-8") as output:
        output.write(credentials.refresh_token)
    print("Refresh token saved. Add it to GitHub Secrets, then remove this local copy.")


if __name__ == "__main__":
    main()
