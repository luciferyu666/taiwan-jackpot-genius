# Compliance and Responsible Gaming

## Required Product Position

Taiwan Jackpot Genius is a lottery data analysis and recommendation platform. It must not imply that AI can guarantee lottery outcomes.

Suggested core wording:

> Taiwan Jackpot Genius recommendations are generated from historical data, statistical features, and model rules. Lottery draws are random. Recommendations are for entertainment and data analysis reference only and do not guarantee winning. Please play within your means. People under 18 may not buy or redeem lottery tickets.

## Avoided Copy

| Avoid | Safer alternative |
| --- | --- |
| Guaranteed higher winning rate | Generated from historical data analysis. |
| Precisely predict the next draw | Statistical model recommendation. |
| Crack the lottery | Analyze historical trends and combination features. |
| Winning numbers | Recommended numbers for reference only. |
| Investment return | Entertainment-oriented data analysis. |
| Hot numbers will appear soon | Hot numbers are historical statistics and do not imply future outcomes. |

## Responsible Gaming Requirements

- Show age 18+ notice in onboarding and key recommendation flows.
- Require users to acknowledge the risk disclaimer before saving recommendations.
- Provide optional budget reminder settings.
- Provide self-check prompts for excessive spending, chasing losses, stress, or financial pressure.
- Do not design UI that pressures users to generate more bets or chase recent losses.

## Privacy Requirements

The member system may store email, recommendation records, preferences, and notification settings. Design should follow data minimization, clear notice, purpose limitation, deletion rights, and incident response.

Minimum controls:

- Hash passwords with Argon2id or bcrypt.
- Use rate limiting and login abuse prevention.
- Store sessions in HttpOnly, Secure, SameSite cookies when possible.
- Keep API tokens short-lived and rotate refresh tokens.
- Encrypt sensitive PII where appropriate.
- Avoid logging passwords, tokens, or full emails.
- Support account and recommendation record deletion.
- Maintain an incident response SOP for personal data leakage.

## Security Checklist

- OWASP Top 10 review before public launch.
- RBAC and audit log for admin dashboard.
- Import file size, format, and source validation.
- Model input/output logging must avoid personal data.
- Encrypted backups and restore tests.

