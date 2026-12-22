%define _unpackaged_files_terminate_build 1

Name: edn-java
Version: 0.7.1
Release: alt1

Summary: Java parser and printer for Extensible Data Notation
License: EPL-1.0
Group: Development/Java
URL: https://github.com/bpsm/edn-java
VCS: https://github.com/bpsm/edn-java.git
Source: %name-%version.tar
Patch0: 0001-jdk21-sequenced-collection.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.sonatype.oss:oss-parent:pom:)

%description
EDN Java reads and writes Extensible Data Notation. It supports tagged
values and custom handlers for parsing and printing application types.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for EDN Java.

%prep
%setup
%autopatch -p1
# Standalone benchmarks require Caliper 0.5-rc1, which Sisyphus lacks.
rm -r src/test/java/us/bpsm/edn/performance
%pom_remove_dep com.google.caliper:caliper
%pom_xpath_set 'pom:dependencies/pom:dependency[pom:artifactId="junit"]/pom:version' 4.13.2
%pom_remove_plugin :maven-source-plugin

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 0.7.1-alt1
- Initial build for ALT.
