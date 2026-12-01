Name: jetbrains-ml-completion-prev-exprs-models
Version: 1.12
Release: alt1

Summary: Python previous-expressions completion models for JetBrains IDEs
# The published model data do not declare a license.
License: Unknown
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/
Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-maven-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)

%description
Model data and a Kotlin loader that rank Python completion candidates
using previous expressions.

%prep
%setup

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.12-alt1
- Initial build for ALT.
