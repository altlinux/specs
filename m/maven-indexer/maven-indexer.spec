%define _unpackaged_files_terminate_build 1

Name: maven-indexer
Version: 7.1.6
Release: alt1

Summary: Indexing and searching Maven repositories
License: Apache-2.0
Group: Development/Java
URL: https://maven.apache.org/maven-indexer/
VCS: https://gitbox.apache.org/repos/asf/maven-indexer.git

Source0: %name-%version.tar
Source1: %name-LICENSE
Patch0: %name-lucene10.patch
Patch1: %name-offline-tests.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.maven:maven-parent:pom:)
BuildRequires: mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-simple)
BuildRequires: mvn(javax.inject:javax.inject)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires: mvn(com.google.inject:guice)
BuildRequires: mvn(org.apache.lucene:lucene-core)
BuildRequires: mvn(org.apache.lucene:lucene-queryparser)
BuildRequires: mvn(org.apache.lucene:lucene-analysis-common)
BuildRequires: mvn(org.apache.lucene:lucene-backward-codecs)
BuildRequires: mvn(org.apache.lucene:lucene-highlighter)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires: mvn(org.apache.maven:maven-model)
BuildRequires: mvn(org.apache.maven.archetype:archetype-catalog)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(org.jsoup:jsoup)
BuildRequires: mvn(commons-cli:commons-cli)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.jmock:jmock)
BuildRequires: mvn(org.eclipse.jetty:jetty-webapp:9.4)

%description
This package provides the parent POM for Apache Maven Indexer modules.

%package core
Summary: Core Maven repository indexer
Group: Development/Java

%description core
Core Maven repository indexer.

%package cli
Summary: Command-line interface for Maven Indexer
Group: Development/Java

%description cli
Command-line interface for Maven Indexer.

%package reader
Summary: Incremental Maven repository index reader
Group: Development/Java

%description reader
Incremental Maven repository index reader.

%package search-api
Summary: Maven repository search API
Group: Development/Java

%description search-api
Maven repository search API.

%package search-backend-indexer
Summary: Lucene backend for Maven repository search
Group: Development/Java

%description search-backend-indexer
Lucene backend for Maven repository search.

%package search-backend-smo
Summary: Maven Central Search API backend
Group: Development/Java

%description search-backend-smo
Maven Central Search API backend.

%package search-backend-remoterepository
Summary: Remote repository backend for Maven search
Group: Development/Java

%description search-backend-remoterepository
Remote repository backend for Maven search.

%package javadoc
Summary: API documentation for Maven Indexer
Group: Development/Documentation

%description javadoc
API documentation for Maven Indexer.

%prep
%setup
# Canonical Apache-2.0 text from Apache Maven Indexer upstream.
cp -p %SOURCE1 LICENSE
%patch0 -p1
# Keep testCompile and local tests; this subset needs two public repositories.
%patch1 -p1
# Demonstration applications are not library publications.
%pom_disable_module indexer-examples
# Style/license audits do not generate production code or run unit tests.
%pom_remove_plugin -r org.gaul:modernizer-maven-plugin
%pom_remove_plugin -r org.apache.rat:apache-rat-plugin
# The system Guice publication contains the normal class JAR.
%pom_xpath_remove \
    "pom:dependency[pom:groupId='com.google.inject']/pom:classifier" . \
    indexer-core indexer-cli search-backend-indexer
# Lucene 10 requires Java 21.
%pom_xpath_set pom:properties/pom:javaVersion 21
%pom_xpath_set pom:properties/pom:lucene.version 10.4.0
# Use the available 9.4 compatibility artifacts for upstream integration tests.
%pom_xpath_set \
    "pom:dependency[pom:groupId='org.eclipse.jetty' and pom:artifactId='jetty-webapp']/pom:version" \
    9.4.58.v20250814
# Source classifier artifacts are not installed.
%mvn_package :::sources: __noinstall
%mvn_package :maven-indexer __default
%mvn_package :indexer-cli:jar:cli cli
%mvn_package :indexer-core core
%mvn_package :indexer-cli cli
%mvn_package :indexer-reader reader
%mvn_package :search-api search-api
%mvn_package :search-backend-indexer search-backend-indexer
%mvn_package :search-backend-smo search-backend-smo
%mvn_package :search-backend-remoterepository search-backend-remoterepository

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles
%doc LICENSE NOTICE

%files core -f .mfiles-core
%doc LICENSE NOTICE

%files cli -f .mfiles-cli
%doc LICENSE NOTICE

%files reader -f .mfiles-reader
%doc LICENSE NOTICE

%files search-api -f .mfiles-search-api
%doc LICENSE NOTICE

%files search-backend-indexer -f .mfiles-search-backend-indexer
%doc LICENSE NOTICE

%files search-backend-smo -f .mfiles-search-backend-smo
%doc LICENSE NOTICE

%files search-backend-remoterepository -f .mfiles-search-backend-remoterepository
%doc LICENSE NOTICE

%files javadoc -f .mfiles-javadoc
%doc LICENSE NOTICE

%changelog
* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 7.1.6-alt1
- Restore Maven Indexer to Sisyphus.
- Build with system Lucene 10.4.

* Wed Nov 22 2017 Igor Vlasenko <viy@altlinux.ru> 5.1.2-alt1_0.4.gite0570bfjpp8
- fixed build with new lucene

* Mon Oct 30 2017 Igor Vlasenko <viy@altlinux.ru> 5.1.2-alt1_0.1.gite0570bfjpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 5.1.1-alt1_9jpp8
- new fc release

* Wed Feb 10 2016 Igor Vlasenko <viy@altlinux.ru> 5.1.1-alt1_8jpp8
- new version

* Tue Oct 09 2012 Igor Vlasenko <viy@altlinux.ru> 4.1.2-alt1_3jpp7
- new version
