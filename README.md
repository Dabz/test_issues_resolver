# Test Issues Resolver

This repository is a test environment for an automated issue resolver system.

## Overview

The issue resolver automatically creates pull requests to address issues opened in this repository. When an issue is created, a GitHub Actions workflow triggers and sends a webhook to a Cloudflare Worker that handles the resolution process.

## How It Works

1. A new issue is opened in this repository
2. The `issue-trigger.yml` workflow is triggered
3. A signed webhook is sent to the Cloudflare Worker
4. If the issue author hasn't authorized yet, a comment with an authorization link is posted
5. Once authorized, the system automatically creates a pull request to resolve the issue

## Authorization

First-time users need to authorize the system by clicking the authorization link that gets posted as a comment on their first issue.

## Workflow

The automated workflow is defined in `.github/workflows/issue-trigger.yml` and handles:
- Webhook payload creation
- HMAC-SHA256 signature generation for security
- Communication with the Cloudflare Worker backend
- Authorization flow for new users

## Password Reset Feature

The repository includes a simple password reset implementation:

### Files

- `password-reset.html` - Request password reset form where users enter their email
- `reset-password-form.html` - New password form accessed via email reset link

### Usage

1. User visits `password-reset.html` and enters their email address
2. System sends a reset link to the user's email (simulated in the demo)
3. User clicks the link in their email, which directs them to `reset-password-form.html`
4. User enters and confirms their new password
5. Password is updated and user can log in with the new credentials

### Integration

To integrate this into your application:

1. Connect the forms to your backend API endpoints
2. Implement secure token generation for password reset links
3. Add email sending functionality
4. Implement password hashing and storage in your database
5. Add token validation and expiration logic
