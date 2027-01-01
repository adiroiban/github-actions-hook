github-actions-hook
===================

GitHub Action code that runs via pull_request_target and updates labels.

See docs at https://docs.github.com/en/actions/tutorials/create-actions/create-a-composite-action

This tries to use stdlib only.

To work on this you will need the GitHub API fine-grained token for repo
"twisted/github-actions-hook" with the following permissions:

* issues: read, write - to manage labels
* pull_requests: read, write - to request a review

Then use the existing sample files to trigger some requests::

    $ GITHUB_EVENT_PATH=test-events/created-pr-comment.json GITHUB_TOKEN=42  python entrypoint.py

