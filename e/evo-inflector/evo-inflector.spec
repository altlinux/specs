Group: Development/Java

Name: evo-inflector
Version: 1.3
Release: alt1

Summary: Implements English pluralization algorithm
License: Apache-2.0
URL: https://github.com/atteo/evo-inflector
VCS: https://github.com/atteo/evo-inflector.git

Source0: https://github.com/atteo/evo-inflector/archive/%{version}.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)

%description
Evo Inflector implements English pluralization algorithm
based on Damian Conway's paper "An Algorithmic Approach to
English Pluralization".

%package javadoc
Group: Development/Java
Summary:       Javadoc for %{name}
BuildArch: noarch

%description javadoc
This package contains javadoc for %{name}.

%prep
%setup -q
# Resolve the POM without the unavailable org.atteo:parent:1.19.
%pom_remove_parent
%pom_xpath_inject pom:project "<groupId>org.atteo</groupId>"
%pom_xpath_remove \
    "pom:dependencies/pom:dependency[pom:artifactId='assertj-core'][2]"
%pom_xpath_inject "pom:dependencies/pom:dependency[pom:artifactId='junit-jupiter']" \
    "<version>5.7.1</version>"
%pom_xpath_inject "pom:dependencies/pom:dependency[pom:artifactId='assertj-core']" \
    "<version>3.19.0</version>"
%pom_xpath_remove "pom:build/pom:pluginManagement"

%mvn_file :%name %name

%build
%mvn_build -- -Dmaven.compiler.release=8 -Dmaven.javadoc.source=1.8 \
    -Dproject.build.sourceEncoding=UTF-8

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 1.3-alt1
- New version.

* Tue Aug 16 2022 Igor Vlasenko <viy@altlinux.org> 1.2.1-alt1_9jpp11
- jdk17 support

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_9jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_8jpp8
- fc29 update

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_7jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_6jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_5jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_4jpp8
- new fc release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_3jpp8
- new fc release

* Thu Feb 11 2016 Igor Vlasenko <viy@altlinux.ru> 1.2.1-alt1_2jpp8
- new version

