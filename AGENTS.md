<!-- SDE-SECURITY-HARDENING-START -->
## Security Hardening Execution Contract

## Project Overview

| Property | Value |
|----------|-------|
| Application | dvra |
| SD Elements Project | [dvra-zp](https://cd.sdelements.com/bunits/igsilve-business-unit/dvra/dvra-zp/) |
| Project ID | 31954 |
| Total Countermeasures | 67 |

## Countermeasure Summary by Category

| Category | Count | Description |
|----------|-------|-------------|
| CODE_FIX | 47 | Code/config changes in repo |
| ML_CODE | 0 | ML security with code to fix |
| ML_DOC | 0 | ML guidance (no ML code) |
| INFRA | 5 | External infrastructure |
| **FILE-TRACKED TOTAL** | **52** | Countermeasures with local skill files |

> **PROCESS countermeasures (15) are noted in SD Elements only -- not tracked locally.**

## Skill Files

| Domain | Countermeasures |
|--------|----------------|
| authentication | 10 |
| authorization | 5 |
| injection | 4 |
| cryptography | 5 |
| secrets-management | 3 |
| shell-security | 11 |
| container-security | 3 |
| api-security | 8 |
| database-security | 2 |
| dependency-management | 1 |

### authentication
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T2 | Secure the password reset mechanism | [skills/authentication/T2-secure-the-password-reset-mechanism/SKILL.md](./skills/authentication/T2-secure-the-password-reset-mechanism/SKILL.md) | 9 | CODE_FIX | Applied | LIBRARY:TA8478 |
| T20 | Generate unique session IDs and reset old IDs after authentication | [skills/authentication/T20-generate-unique-session-ids-and-reset-old-ids-after-authenti/SKILL.md](./skills/authentication/T20-generate-unique-session-ids-and-reset-old-ids-after-authenti/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |
| T69 | Strong password requirements for server-to-server system accounts | [skills/authentication/T69-strong-password-requirements-for-server-to-server-system-acc/SKILL.md](./skills/authentication/T69-strong-password-requirements-for-server-to-server-system-acc/SKILL.md) | 8 | CODE_FIX | Applied | LIBRARY:TA8615 |
| T70 | Implement account lockout or authentication throttling for system accounts | [skills/authentication/T70-implement-account-lockout-or-authentication-throttling-for-s/SKILL.md](./skills/authentication/T70-implement-account-lockout-or-authentication-throttling-for-s/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T281 | Follow best practices when handling access tokens (API tokens) | [skills/authentication/T281-follow-best-practices-when-handling-access-tokens-api-tokens/SKILL.md](./skills/authentication/T281-follow-best-practices-when-handling-access-tokens-api-tokens/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T284 | Generate secure access tokens (API tokens) | [skills/authentication/T284-generate-secure-access-tokens-api-tokens/SKILL.md](./skills/authentication/T284-generate-secure-access-tokens-api-tokens/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |
| T338 | Control access to resources through user authentication and authorization | [skills/authentication/T338-control-access-to-resources-through-user-authentication-and/SKILL.md](./skills/authentication/T338-control-access-to-resources-through-user-authentication-and/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |
| T394 | Secure one-time passwords (OTP) | [skills/authentication/T394-secure-one-time-passwords-otp/SKILL.md](./skills/authentication/T394-secure-one-time-passwords-otp/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |
| T558 | Authenticate all other components before any network communication with them | [skills/authentication/T558-authenticate-all-other-components-before-any-network-communi/SKILL.md](./skills/authentication/T558-authenticate-all-other-components-before-any-network-communi/SKILL.md) | 9 | INFRA | Documented | TEMPLATE |
| T1919 | Use JSON Web Token (JWT) securely | [skills/authentication/T1919-use-json-web-token-jwt-securely/SKILL.md](./skills/authentication/T1919-use-json-web-token-jwt-securely/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |

### authorization
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T50 | Use indirect object reference maps if accessing files | [skills/authorization/T50-use-indirect-object-reference-maps-if-accessing-files/SKILL.md](./skills/authorization/T50-use-indirect-object-reference-maps-if-accessing-files/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T184 | Perform authorization checks on RESTful web services | [skills/authorization/T184-perform-authorization-checks-on-restful-web-services/SKILL.md](./skills/authorization/T184-perform-authorization-checks-on-restful-web-services/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |
| T378 | Authorize every request for data objects | [skills/authorization/T378-authorize-every-request-for-data-objects/SKILL.md](./skills/authorization/T378-authorize-every-request-for-data-objects/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T2598 | Implement query-level access control | [skills/authorization/T2598-implement-query-level-access-control/SKILL.md](./skills/authorization/T2598-implement-query-level-access-control/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T2600 | Control the result set size returned by a query | [skills/authorization/T2600-control-the-result-set-size-returned-by-a-query/SKILL.md](./skills/authorization/T2600-control-the-result-set-size-returned-by-a-query/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |

### injection
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| CT435 | Bind variables in SQL statements - Oleg Test | [skills/injection/CT435-bind-variables-in-sql-statements-oleg-test/SKILL.md](./skills/injection/CT435-bind-variables-in-sql-statements-oleg-test/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |
| T38 | Bind variables in SQL statements | [skills/injection/T38-bind-variables-in-sql-statements/SKILL.md](./skills/injection/T38-bind-variables-in-sql-statements/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |
| T43 | Avoid unsafe operating system interaction | [skills/injection/T43-avoid-unsafe-operating-system-interaction/SKILL.md](./skills/injection/T43-avoid-unsafe-operating-system-interaction/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |
| T2599 | Protect against connection string parameter pollution | [skills/injection/T2599-protect-against-connection-string-parameter-pollution/SKILL.md](./skills/injection/T2599-protect-against-connection-string-parameter-pollution/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |

### cryptography
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T21 | Ensure all data in transit is encrypted using a secure TLS channel | [skills/cryptography/T21-ensure-all-data-in-transit-is-encrypted-using-a-secure-tls-c/SKILL.md](./skills/cryptography/T21-ensure-all-data-in-transit-is-encrypted-using-a-secure-tls-c/SKILL.md) | 8 | INFRA | Documented | LIBRARY:TA8620 |
| T59 | Use standard libraries for cryptography | [skills/cryptography/T59-use-standard-libraries-for-cryptography/SKILL.md](./skills/cryptography/T59-use-standard-libraries-for-cryptography/SKILL.md) | 8 | CODE_FIX | Applied | LIBRARY:TA8547 |
| T60 | Use correct and approved cryptographic algorithms, parameters, and key lengths | [skills/cryptography/T60-use-correct-and-approved-cryptographic-algorithms-parameters/SKILL.md](./skills/cryptography/T60-use-correct-and-approved-cryptographic-algorithms-parameters/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T151 | Use cryptographically secure random numbers | [skills/cryptography/T151-use-cryptographically-secure-random-numbers/SKILL.md](./skills/cryptography/T151-use-cryptographically-secure-random-numbers/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |
| T156 | Validate certificate and its chain of trust properly | [skills/cryptography/T156-validate-certificate-and-its-chain-of-trust-properly/SKILL.md](./skills/cryptography/T156-validate-certificate-and-its-chain-of-trust-properly/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |

### secrets-management
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T76 | Do not hardcode passwords | [skills/secrets-management/T76-do-not-hardcode-passwords/SKILL.md](./skills/secrets-management/T76-do-not-hardcode-passwords/SKILL.md) | 10 | CODE_FIX | Applied | LIBRARY:TA8509 |
| T214 | Protect confidential files on operating system or server | [skills/secrets-management/T214-protect-confidential-files-on-operating-system-or-server/SKILL.md](./skills/secrets-management/T214-protect-confidential-files-on-operating-system-or-server/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |
| T295 | Avoid storing unencrypted confidential data without access control mechanisms | [skills/secrets-management/T295-avoid-storing-unencrypted-confidential-data-without-access-c/SKILL.md](./skills/secrets-management/T295-avoid-storing-unencrypted-confidential-data-without-access-c/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |

### shell-security
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T4433 | Prevent path environment attacks (Bash/Shell) | [skills/shell-security/T4433-prevent-path-environment-attacks-bash-shell/SKILL.md](./skills/shell-security/T4433-prevent-path-environment-attacks-bash-shell/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |
| T4434 | Prevent injection attacks (Bash/Shell) | [skills/shell-security/T4434-prevent-injection-attacks-bash-shell/SKILL.md](./skills/shell-security/T4434-prevent-injection-attacks-bash-shell/SKILL.md) | 8 | CODE_FIX | Applied | LIBRARY:TA8524 |
| T4435 | Prevent path traversal and file path manipulation (Bash/Shell) | [skills/shell-security/T4435-prevent-path-traversal-and-file-path-manipulation-bash-shell/SKILL.md](./skills/shell-security/T4435-prevent-path-traversal-and-file-path-manipulation-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | LIBRARY:TA8554 |
| T4436 | Protect directory writing and reading (Bash/Shell) | [skills/shell-security/T4436-protect-directory-writing-and-reading-bash-shell/SKILL.md](./skills/shell-security/T4436-protect-directory-writing-and-reading-bash-shell/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T4437 | Prevent input file attacks (Bash/Shell) | [skills/shell-security/T4437-prevent-input-file-attacks-bash-shell/SKILL.md](./skills/shell-security/T4437-prevent-input-file-attacks-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | TEMPLATE |
| T4438 | Prevent file upload vulnerabilities (Bash/Shell) | [skills/shell-security/T4438-prevent-file-upload-vulnerabilities-bash-shell/SKILL.md](./skills/shell-security/T4438-prevent-file-upload-vulnerabilities-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | LIBRARY:TA8520 |
| T4439 | Prevent authentication attacks (Bash/Shell) | [skills/shell-security/T4439-prevent-authentication-attacks-bash-shell/SKILL.md](./skills/shell-security/T4439-prevent-authentication-attacks-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | TEMPLATE |
| T4440 | Enforce access controls (Bash/Shell) | [skills/shell-security/T4440-enforce-access-controls-bash-shell/SKILL.md](./skills/shell-security/T4440-enforce-access-controls-bash-shell/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T4441 | Prevent attacks related to environmental vulnerabilities (Bash/Shell) | [skills/shell-security/T4441-prevent-attacks-related-to-environmental-vulnerabilities-bas/SKILL.md](./skills/shell-security/T4441-prevent-attacks-related-to-environmental-vulnerabilities-bas/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T4442 | Manage and protect script processes (Bash/Shell) | [skills/shell-security/T4442-manage-and-protect-script-processes-bash-shell/SKILL.md](./skills/shell-security/T4442-manage-and-protect-script-processes-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | TEMPLATE |
| T4443 | Prevent cryptographic failures (Bash/Shell) | [skills/shell-security/T4443-prevent-cryptographic-failures-bash-shell/SKILL.md](./skills/shell-security/T4443-prevent-cryptographic-failures-bash-shell/SKILL.md) | 8 | CODE_FIX | Documented | TEMPLATE |

### container-security
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T2256 | Authenticate and log all access to registries containing sensitive or proprietary images | [skills/container-security/T2256-authenticate-and-log-all-access-to-registries-containing-sen/SKILL.md](./skills/container-security/T2256-authenticate-and-log-all-access-to-registries-containing-sen/SKILL.md) | 8 | INFRA | Documented | TEMPLATE |
| T4746 | Ensure container images are secure | [skills/container-security/T4746-ensure-container-images-are-secure/SKILL.md](./skills/container-security/T4746-ensure-container-images-are-secure/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |
| T4751 | Reduce the attack surface of container images | [skills/container-security/T4751-reduce-the-attack-surface-of-container-images/SKILL.md](./skills/container-security/T4751-reduce-the-attack-surface-of-container-images/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |

### api-security
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T35 | Fine-tune HTTP server settings | [skills/api-security/T35-fine-tune-http-server-settings/SKILL.md](./skills/api-security/T35-fine-tune-http-server-settings/SKILL.md) | 9 | CODE_FIX | Applied | TEMPLATE |
| T49 | Disable and remove debug capabilities and code/data, and prepare application for release | [skills/api-security/T49-disable-and-remove-debug-capabilities-and-code-data-and-prep/SKILL.md](./skills/api-security/T49-disable-and-remove-debug-capabilities-and-code-data-and-prep/SKILL.md) | 7 | CODE_FIX | Applied | LIBRARY:TA8625 |
| T374 | Offload HTTP request handling to dedicated modules | [skills/api-security/T374-offload-http-request-handling-to-dedicated-modules/SKILL.md](./skills/api-security/T374-offload-http-request-handling-to-dedicated-modules/SKILL.md) | 7 | INFRA | Documented | TEMPLATE |
| T536 | Restrict the size of incoming messages in services | [skills/api-security/T536-restrict-the-size-of-incoming-messages-in-services/SKILL.md](./skills/api-security/T536-restrict-the-size-of-incoming-messages-in-services/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T573 | Prevent UDDI/ebXML spoofing | [skills/api-security/T573-prevent-uddi-ebxml-spoofing/SKILL.md](./skills/api-security/T573-prevent-uddi-ebxml-spoofing/SKILL.md) | 8 | INFRA | Documented | TEMPLATE |
| T1362 | Perform message throttling in Web APIs | [skills/api-security/T1362-perform-message-throttling-in-web-apis/SKILL.md](./skills/api-security/T1362-perform-message-throttling-in-web-apis/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |
| T1365 | Mitigate Server Side Request Forgery | [skills/api-security/T1365-mitigate-server-side-request-forgery/SKILL.md](./skills/api-security/T1365-mitigate-server-side-request-forgery/SKILL.md) | 8 | CODE_FIX | Applied | LIBRARY:TA8521 |
| T2139 | Prevent information exposure through APIs | [skills/api-security/T2139-prevent-information-exposure-through-apis/SKILL.md](./skills/api-security/T2139-prevent-information-exposure-through-apis/SKILL.md) | 7 | CODE_FIX | Applied | TEMPLATE |

### database-security
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T19 | Restrict Application's Access to Database | [skills/database-security/T19-restrict-application-s-access-to-database/SKILL.md](./skills/database-security/T19-restrict-application-s-access-to-database/SKILL.md) | 8 | CODE_FIX | Documented | LIBRARY:TA8571 |
| T2602 | Log typical database and server activities and related metadata | [skills/database-security/T2602-log-typical-database-and-server-activities-and-related-metad/SKILL.md](./skills/database-security/T2602-log-typical-database-and-server-activities-and-related-metad/SKILL.md) | 8 | CODE_FIX | Applied | TEMPLATE |

### dependency-management
| ID | Title | Skill File | Priority | Category | Status | Source |
|----|-------|-----------|----------|----------|--------|--------|
| T186 | Use recommended settings and the latest patches for third party libraries and software | [skills/dependency-management/T186-use-recommended-settings-and-the-latest-patches-for-third-pa/SKILL.md](./skills/dependency-management/T186-use-recommended-settings-and-the-latest-patches-for-third-pa/SKILL.md) | 10 | CODE_FIX | Applied | TEMPLATE |

## Completion Requirements

**ALL 52 file-tracked countermeasures must be addressed. No exceptions.**

### Progress Tracking

| Domain | Total | Applied | Documented | Remaining |
|--------|-------|---------|------------|-----------|
| authentication | 10 | 9 | 1 | 0 |
| authorization | 5 | 5 | 0 | 0 |
| injection | 4 | 4 | 0 | 0 |
| cryptography | 5 | 4 | 1 | 0 |
| secrets-management | 3 | 3 | 0 | 0 |
| shell-security | 11 | 5 | 6 | 0 |
| container-security | 3 | 2 | 1 | 0 |
| api-security | 8 | 6 | 2 | 0 |
| database-security | 2 | 1 | 1 | 0 |
| dependency-management | 1 | 1 | 0 | 0 |
| **TOTAL** | **52** | **40** | **12** | **0** |

**Remaining MUST reach 0 before completion.**

## Verification Checklist

- [ ] All CODE_FIX countermeasures have fixes applied
- [ ] All fixes are in ORIGINAL files (no *_secure.* alternatives)
- [ ] All non-code items documented with justification
- [ ] Total addressed = 52
<!-- SDE-SECURITY-HARDENING-END -->
