%define _unpackaged_files_terminate_build 1

Name: openregex
Version: 1.1.1
Release: alt1

Summary: Token-based regular expression engine for Java
License: LGPL-3.0-only
Group: Development/Java
URL: https://github.com/knowitall/openregex
VCS: https://github.com/knowitall/openregex

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.sonatype.oss:oss-parent:pom:) = 7
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(junit:junit) = 4.13.2
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin) = 3.14.0

BuildArch: noarch

%description
OpenRegex is a regular expression engine for matching sequences of
user-defined objects, including tokenized natural language data.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for OpenRegex.

%prep
%setup -q
%pom_remove_dep com.google.code.findbugs:jsr305
# The Scala suites need unavailable scala-maven-plugin 3.0.1 and Specs2 2.10.
# Preserve their sources; run the independent upstream Java MinMaxTest normally.
%pom_remove_plugin net.alchim31.maven:scala-maven-plugin
%pom_remove_dep org.scala-lang:scala-library
%pom_remove_dep org.specs2:specs2_2.10
%pom_remove_dep org.scalacheck:scalacheck_2.10
%pom_change_dep com.google.guava:guava:15.0 com.google.guava:guava:33.8.0-jre
%pom_change_dep junit:junit:4.10 junit:junit:4.13.2
%pom_xpath_set 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:version' 3.14.0
%pom_xpath_set 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8
%pom_xpath_set 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-openregex
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 13 2026 Ivan Khanas <xeno@altlinux.org> 1.1.1-alt1
- Initial build for ALT.
