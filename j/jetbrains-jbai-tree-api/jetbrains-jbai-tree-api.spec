%define _unpackaged_files_terminate_build 1

Name: jetbrains-jbai-tree-api
Version: 2.1.0
Release: alt1

Summary: JetBrains Cloud Platform dependency parsing client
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
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-kotlinx-json-jvm)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(io.ktor:ktor-client-content-negotiation-jvm)
BuildRequires: mvn(cloud.jetbrains.sdk:jcp-sdk-http-client-runtime-jvm)

BuildArch: noarch

%description
JetBrains Cloud Platform dependency parsing client.

%prep
%setup
install -m 0644 %SOURCE1 %SOURCE2 .

%build
%gradle_publish -Pkotlin.stdlib.default.dependency=false

%install
%gradle_register --artifacts=jbai-tree-api
%gradle_install

%check
%gradle_check -Pkotlin.stdlib.default.dependency=false

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 2.1.0-alt1
- Initial build for ALT.
