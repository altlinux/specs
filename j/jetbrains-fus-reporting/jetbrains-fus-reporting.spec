%define _unpackaged_files_terminate_build 1
%define _mavenrepolocal %{_builddir}/%{name}-%{version}/.m2

Name: jetbrains-fus-reporting
Version: 2.0.253
Release: alt1

Summary: JetBrains FUS event schema and validation libraries
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/com/jetbrains/fus/reporting/

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: java-17-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin.jvm:org.jetbrains.kotlin.jvm.gradle.plugin:pom:)
BuildRequires: mvn(org.jetbrains.kotlin.multiplatform:org.jetbrains.kotlin.multiplatform.gradle.plugin:pom:)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-kotlin)

%description
JVM libraries for FUS event schemas, validation,
anonymization, reporting configuration and their client API.

%prep
%setup -q

%build
%gradle_publish --max-workers=3 \
    -Dmaven.repo.local="%_mavenrepolocal/repository"

%install
%gradle_register
%gradle_install

%check
%gradle_check --max-workers=3

%files -f .mfiles
%doc LICENSE SOURCE-PROVENANCE

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 2.0.253-alt1
- Initial build for ALT.
