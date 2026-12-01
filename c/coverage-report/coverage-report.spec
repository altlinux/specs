%define _unpackaged_files_terminate_build 1

Name: coverage-report
Version: 1.0.27
Release: alt1

Summary: HTML coverage report generator
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/coverage-report
VCS: https://github.com/JetBrains/coverage-report

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.jetbrains.intellij.deps:intellij-coverage-agent)

Requires: mvn(org.jetbrains.intellij.deps:intellij-coverage-agent)

BuildArch: noarch

%description
Coverage Report is JetBrains' HTML coverage report generator used by
IntelliJ IDEA. This package publishes the upstream
org.jetbrains.intellij.deps:coverage-report artifact.

%package javadoc
Summary: Javadoc for coverage-report
Group: Development/Java

%description javadoc
Javadoc documentation for the coverage-report library.

%prep
%setup -q
%patch0 -p1

%build
%gradle_publish -PcoverageReportVersion=%version

%install
%gradle_register --artifacts=coverage-report
%gradle_register_javadoc --artifacts=coverage-report
%gradle_install

%check
%gradle_check -PcoverageReportVersion=%version

%files -f .mfiles
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 1.0.27-alt1
- Package the HTML coverage report generator and its Javadoc.
