%define _unpackaged_files_terminate_build 1

Name: jetbrains-jcp-sdk-runtime
Version: 9.1.3
Release: alt1

Summary: HTTP client runtime for JetBrains Cloud Platform SDKs
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/jcp/github-mirror-public

Source: %name-%version.tar
Source1: build.gradle
Source2: settings.gradle

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(io.github.oshai:kotlin-logging-jvm)
BuildRequires: mvn(io.ktor:ktor-client-content-negotiation-jvm)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-kotlinx-json-jvm)

BuildArch: noarch

%description
HTTP client transport for JetBrains Cloud Platform JVM SDKs.

%package http-shared
Summary: Shared HTTP types for JetBrains Cloud Platform SDKs
Group: Development/Java

%description http-shared
Common HTTP data types for JetBrains Cloud Platform JVM SDKs.

%package json
Summary: JSON serialization for JetBrains Cloud Platform SDKs
Group: Development/Java

%description json
JSON serializers for JetBrains Cloud Platform JVM SDKs.

%prep
%setup
install -m 0644 %SOURCE1 %SOURCE2 .

%build
%gradle_publish -Pkotlin.stdlib.default.dependency=false

%install
# Keep the original JVM dependency coordinates in the registered descriptors.
for pom in published-poms/*.pom; do
    artifact=$(basename "$pom" .pom)
    repo=%_mavenrepolocal/repository/cloud/jetbrains/sdk
    install -m 0644 "$pom" "$repo/$artifact/%version/$artifact-%version.pom"
done

%mvn_package cloud.jetbrains.sdk:jcp-sdk-http-shared-runtime-jvm http-shared
%mvn_package cloud.jetbrains.sdk:jcp-sdk-json-jvm json
%gradle_register --artifacts=jcp-sdk-http-client-runtime-jvm-,jcp-sdk-http-shared-runtime-jvm-,jcp-sdk-json-jvm-
%gradle_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%files http-shared -f .mfiles-http-shared

%files json -f .mfiles-json

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 9.1.3-alt1
- Initial build for ALT.
