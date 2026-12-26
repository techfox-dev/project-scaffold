# Native apps

Defaults for SwiftUI and Kotlin projects. Confirm current SDK, store and minimum OS requirements before pinning versions.

| Area | iOS | Android |
| --- | --- | --- |
| Language and UI | Swift, SwiftUI | Kotlin, Jetpack Compose, Material 3 |
| State | `@Observable` models, async/await | ViewModel, StateFlow, coroutines |
| Navigation | NavigationStack | Navigation Compose |
| Networking | URLSession, or swift-openapi-generator | Ktor or Retrofit, or OpenAPI Generator |
| Local data | SwiftData | Room, DataStore for settings |
| Secrets and tokens | Keychain | Android Keystore. Exclude tokens from backups |
| Dependency injection | Initializers and environment | Hilt |
| Packages | Swift Package Manager | Gradle Kotlin DSL with a version catalog |
| Tests | Swift Testing, XCUITest | JUnit, Compose UI tests |
| Push | APNs | Firebase Cloud Messaging |
| Beta channel | TestFlight | Play internal testing |
| Store disclosures | Privacy manifest and privacy labels | Data safety form |

## Ask before starting

Minimum OS version, phone only or tablets too, bundle ID and application ID, developer account owner, offline needs, deep links and required permissions.

## Create the project

- **iOS**: use the Xcode App template. If the project file must be generated or reviewed as text, propose Tuist or XcodeGen. Building requires macOS with Xcode.
- **Android**: use the Android Studio Empty Activity template, which uses Compose. Commit the Gradle wrapper.

## Working with a backend

- Generate both clients from one OpenAPI or GraphQL schema. tRPC does not serve Swift or Kotlin clients.
- Supabase, Firebase, Convex, Appwrite and Clerk publish Swift and Kotlin or Android SDKs. Better Auth has no official Swift or Kotlin client, so prefer one of those for sign-in or budget for custom client code.
- Released apps cannot be recalled. Keep the API backward compatible and add a minimum supported version check.
- Digital goods may have to use StoreKit or Play Billing. Check the current store rules for each region.

## First proof

Sign in, load one protected record, restart the app offline, then install a signed build on a physical device through the beta channel.
