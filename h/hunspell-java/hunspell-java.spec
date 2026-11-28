%define _unpackaged_files_terminate_build 1

Name: hunspell-java
Version: 2.1.2
Release: alt1

Summary: Java bindings for Hunspell
License: Apache-2.0
Group: Development/Java
URL: https://gitlab.com/dumonts/hunspell-java
VCS: https://gitlab.com/dumonts/hunspell-java.git
Source: %name-%version.tar
Patch0: 0001-Test-suggestions-for-a-misspelling.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: libhunspell
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.java.dev.jna:jna)

Requires: libhunspell

%description
Java bindings for the system Hunspell spelling and morphological analyzer.

%prep
%setup
%autopatch -p1
%pom_xpath_set '/pom:project/pom:version' %version
%pom_change_dep net.java.dev.jna:jna-platform net.java.dev.jna:jna
%pom_remove_plugin :maven-jnaerator-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%build
%mvn_build -j -s

%install
%mvn_install

%files -f .mfiles-hunspell
%doc LICENSE

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 2.1.2-alt1
- Initial build for ALT.
