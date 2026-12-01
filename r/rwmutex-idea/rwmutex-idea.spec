Name: rwmutex-idea
Version: 0.0.10
Release: alt1

Summary: Coroutine read/write mutex implementation for IntelliJ IDEA
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/intellij/deps/rwmutex-idea/
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-gradle
BuildRequires: maven-local
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: kotlinx-atomicfu
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)

%description
Coroutine-based read/write mutex implementations published for IntelliJ IDEA,
including the write-intent mutex and cancellable queue synchronizer.

%prep
%setup

%build
%gradle_publish

%install
%gradle_register --artifacts=rwmutex-idea-
%gradle_install

%files -f .mfiles
%doc LICENSE README.md

%changelog
* Sun Nov 15 2026 Ivan Khanas <xeno@altlinux.org> 0.0.10-alt1
- Initial build for ALT.
