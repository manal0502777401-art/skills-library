# 📦 `sonarqube`

- **التصنيف:** 💻 [هندسة البرمجيات وجودة الكود و GitHub](../README.md) (`Software Engineering, QA & GitHub`)
- **عدد المهارات:** 13
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`sonar-analyze`** | 📦 إضافة | Analyze a file for quality and security issues using SonarQube |
| **`sonar-coverage`** | 📦 إضافة | Find files with low test coverage and inspect uncovered lines in a SonarQube project (project key optional when MCP integration already defines the default project) |
| **`sonar-dependency-risks`** | 📦 إضافة | Search for software composition analysis (SCA) dependency risks in a SonarQube project (project key optional when MCP integration already defines the default project) |
| **`sonar-duplication`** | 📦 إضافة | Find files with code duplications in a SonarQube project and inspect duplication blocks for a file (project key optional when MCP integration already defines the default project) |
| **`sonar-fix-issue`** | 📦 إضافة | Fix a specific SonarQube issue in code by rule key and location |
| **`sonar-install-cli`** | 📦 إضافة | Installs sonarqube-cli when it is missing, or updates it to the latest version through the route it was installed with (install script, Homebrew or mise). Use when the user asks to install or update the SonarQube CLI, when `sonar` is not found, when a `sonar` command is too old for what is needed, or when another skill needs the CLI. |
| **`sonar-integrate`** | 📦 إضافة | Installs sonarqube-cli if not already installed, authenticates, and integrates SonarQube with the current agent (installs analysis hooks & SonarQube MCP Server). Use when the user wants to set up SonarQube integration or asks to configure SonarQube. |
| **`sonar-list-issues`** | 📦 إضافة | Search and filter SonarQube issues for a project, branch, or pull request via sonarqube-cli (`-p` is always required on the CLI; resolve the key from user arguments or sonar-project.properties) |
| **`sonar-list-projects`** | 📦 إضافة | List SonarQube projects accessible to the current user |
| **`sonar-login`** | 📦 إضافة | Logs sonarqube-cli in to SonarQube Cloud or SonarQube Server: checks the current login, asks for the connection type, and builds the `sonar auth login` command for the user to run. Use when the user asks to login, login or re-authenticate to SonarQube, when a `sonar` command reports that it is not logged in, or when another skill needs a login. |
| **`sonar-onboard`** | 📦 إضافة | Connects the current repository to a SonarQube project through `sonar init`: logs in, selects the organization, links an existing project or creates one bound to the repository, and reports its analysis results. Use when the user asks to set up SonarQube for this repository, onboard or connect it to SonarQube, find security vulnerabilities, or check this repo's code quality, when the repository is not linked to a SonarQube project yet, or to add the remaining project roots of a partly onboarded monorepo. It reuses a SonarQube project that already exists for the repository. To wire the agent itself (hooks, MCP Server), use sonar-integrate instead. |
| **`sonar-quality-gate`** | 📦 إضافة | Show SonarQube quality gate status for a project — pass/fail and each condition (metric key, threshold, actual value), plus worst-offender breakdowns. Project key optional — resolved from `sonar-project.properties` or the MCP integration default. |
| **`sonar-triage-dependency-risks`** | 📦 إضافة | Triage SonarQube SCA dependency risks by CVE reachability, prepare safe UI writeups, and optionally bundle confirmed package fixes. |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة sonarqube ضمن تصنيف هندسة البرمجيات وجودة الكود و GitHub لمساعدتي في: [اكتب وصف مهمتك هنا]
```
