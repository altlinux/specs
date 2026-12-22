%define _unpackaged_files_terminate_build 1

Name: permit-reflect
Version: 0.4
Release: alt1

Summary: Java reflection compatibility library
License: MIT
Group: Development/Java
URL: https://github.com/nqzero/permit-reflect
VCS: https://github.com/nqzero/permit-reflect.git

Source0: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel

%description
Java reflection compatibility library used by Java service wrappers and
other applications that support multiple versions of Java.

%package javadoc
Summary: API documentation for %name
Group: Development/Java
BuildArch: noarch

%description javadoc
API documentation for %name.

%prep
%setup -q
%pom_remove_parent
%pom_xpath_set pom:properties/pom:maven.compiler.source 8
%pom_xpath_set pom:properties/pom:maven.compiler.target 8

%build
%mvn_build -s -- -Ddoclint=none

%install
%mvn_install

%files -f .mfiles-permit-reflect
%doc License

%files javadoc -f .mfiles-javadoc

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 0.4-alt1
- Initial build for ALT.
