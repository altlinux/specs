%define _unpackaged_files_terminate_build 1

Name: crac
Version: 1.4.0
Release: alt1

Summary: Java API for Coordinated Restore at Checkpoint
License: BSD-2-Clause
Group: Development/Java
URL: https://github.com/CRaC/org.crac
VCS: https://github.com/CRaC/org.crac.git

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local

%description
CRaC provides Java APIs for coordinating checkpoint and restore with a
CRaC-enabled JVM. The API can also be loaded on a regular JDK.

%prep
%setup -q
%pom_remove_plugin :maven-release-plugin

%build
%mvn_package :crac %name
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%changelog
* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 1.4.0-alt1
- Initial build for ALT.
