%define _unpackaged_files_terminate_build 1
%define _without_javadoc 1

Name: semver4j
Version: 3.1.0
Release: alt1

Summary: Java library for parsing and comparing semantic versions
License: MIT
Group: Development/Java
URL: https://github.com/vdurmont/semver4j
VCS: https://github.com/vdurmont/semver4j

Source0: %name-%version.tar
Patch0: %name-%version.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.mockito:mockito-subclass)

%description
semver4j is a Java library for parsing, comparing and working with semantic
versions.

%prep
%setup -q
%autopatch -p1

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.md

%changelog
* Fri Nov 20 2026 Ivan Khanas <xeno@altlinux.org> 3.1.0-alt1
- Initial build for ALT.
