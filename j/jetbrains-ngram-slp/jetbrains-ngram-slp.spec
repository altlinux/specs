%define _unpackaged_files_terminate_build 1

Name: jetbrains-ngram-slp
Version: 0.0.3
Release: alt1

Summary: N-gram models for IntelliJ code completion
License: MIT
Group: Development/Java
URL: https://github.com/SLP-team/SLP-Core

# JetBrains Maven publication imported into the Gear source tree:
# https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/intellij/deps/completion/ngram-slp/0.0.3/
Source0: %name-%version.tar
Patch0: %name-system.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-maven-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: java-21-openjdk-devel

BuildArch: noarch

%description
Java and Kotlin library with n-gram language models and counters
used in IntelliJ code completion.

%prep
%setup
%autopatch -p1

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-ngram-slp
%doc LICENSE
%doc %_javadocdir/%name

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.0.3-alt1
- Initial build for ALT.
