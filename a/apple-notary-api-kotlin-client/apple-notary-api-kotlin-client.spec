%define _unpackaged_files_terminate_build 1

Name: apple-notary-api-kotlin-client
Version: 2.0.4
Release: alt1

Summary: Apple Notary API client for Kotlin
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/apple-notary-api-kotlin-client
VCS: https://github.com/JetBrains/apple-notary-api-kotlin-client.git
BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-offline-build.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: rpm-build-java-osgi
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(io.ktor:ktor-client-logging-jvm)
BuildRequires: mvn(io.ktor:ktor-client-content-negotiation-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-kotlinx-json-jvm)
BuildRequires: mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires: mvn(com.auth0:java-jwt)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
A Kotlin JVM client for submitting software to the Apple Notary API
and retrieving submission status and logs.

%prep
%setup -q
%autopatch -p1

%build
%gradle_publish

%install
%gradle_register --artifacts=%name
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 2.0.4-alt1
- Initial build for ALT Linux.
