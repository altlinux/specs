%define _unpackaged_files_terminate_build 1

Name: jackson-datatype-joda
Version: 2.23.0
Release: alt1

Summary: Jackson data type module for Joda-Time
License: Apache-2.0
Group: Development/Java
URL: https://github.com/FasterXML/jackson-datatype-joda
VCS: https://github.com/FasterXML/jackson-datatype-joda.git

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(joda-time:joda-time)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-source-plugin)

BuildArch: noarch

%description
Jackson module providing support for Joda-Time data types.

%package javadoc
Summary: Javadoc for %{name}
Group: Development/Java
BuildArch: noarch

%description javadoc
API documentation for %{name}.

%prep
%setup -q
%pom_xpath_set pom:parent/pom:version 2.22.4
# These upstream publication plugins are unavailable in the offline RPM build.
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin
%pom_remove_plugin org.gradlex:gradle-module-metadata-maven-plugin
sed -i '/do_not_remove: published-with-gradle-metadata/d' pom.xml

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc release-notes
%doc --no-dereference LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Fri Nov 13 2026 Ivan Khanas <xeno@altlinux.org> 2.23.0-alt1
- New version.

* Sat Jul 13 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.8-alt1_1jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_3jpp8
- fc29 update

* Tue May 15 2018 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_2jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_3jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_2jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_1jpp8
- new version

* Tue Dec 06 2016 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_2jpp8
- new version

* Wed Feb 03 2016 Igor Vlasenko <viy@altlinux.ru> 2.5.0-alt1_1jpp8
- new version

* Thu Jan 28 2016 Igor Vlasenko <viy@altlinux.ru> 2.5.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies
