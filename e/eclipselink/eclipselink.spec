Name: eclipselink
Version: 5.0.2
Release: alt1

Summary: EclipseLink persistence framework
License: EPL-2.0 or BSD-3-Clause
Group: Development/Java
URL: https://eclipse.dev/eclipselink/
VCS: https://github.com/eclipse-ee4j/eclipselink.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-EclipseLink-JPA-provider-and-its-mapping-l.patch
Patch1: 0002-Use-the-default-OSGi-version-for-unversioned-importe.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: git-core
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.sun.xml.bind:jaxb-impl)
BuildRequires: mvn(com.sun.xml.bind:jaxb-xjc)
BuildRequires: mvn(com.tngtech.archunit:archunit)
BuildRequires: mvn(jakarta.activation:jakarta.activation-api)
BuildRequires: mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires: mvn(jakarta.enterprise:jakarta.enterprise.cdi-api:4.1.0)
BuildRequires: mvn(jakarta.jms:jakarta.jms-api)
BuildRequires: mvn(jakarta.json:jakarta.json-api) >= 2.1
BuildRequires: mvn(jakarta.mail:jakarta.mail-api)
BuildRequires: mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires: mvn(jakarta.resource:jakarta.resource-api)
BuildRequires: mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires: mvn(jakarta.validation:jakarta.validation-api)
BuildRequires: mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:buildnumber-maven-plugin)
BuildRequires: mvn(org.eclipse.angus:angus-activation)
BuildRequires: mvn(org.eclipse.angus:angus-mail)
BuildRequires: mvn(org.eclipse.ee4j:project:pom:)
BuildRequires: mvn(org.eclipse.parsson:parsson)
BuildRequires: mvn(org.glassfish.expressly:expressly)
BuildRequires: mvn(org.glassfish.jersey.core:jersey-common)
BuildRequires: mvn(org.hibernate.validator:hibernate-validator)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-tree)

%description
EclipseLink implements Jakarta Persistence and XML and JSON mapping.
This package provides the Maven parent POMs and dependency management.

%package core
Summary: EclipseLink persistence engine
Group: Development/Java

%description core
Shared object mapping, database access and persistence services.

%package jpa
Summary: EclipseLink Jakarta Persistence provider
Group: Development/Java

%description jpa
The EclipseLink implementation of Jakarta Persistence.

%package jpql
Summary: EclipseLink Jakarta Persistence Query Language parser
Group: Development/Java

%description jpql
Parser and validators for Jakarta Persistence queries.

%package json
Summary: EclipseLink JSON mapping
Group: Development/Java

%description json
JSON mapping support for EclipseLink entities.

%package modelgen
Summary: EclipseLink Jakarta Persistence metamodel processor
Group: Development/Java

%description modelgen
Annotation processor for generating the Jakarta Persistence static metamodel.

%package moxy
Summary: EclipseLink Jakarta XML Binding provider
Group: Development/Java

%description moxy
MOXy object-to-XML mapping and Jakarta XML Binding support.

%prep
%setup
%autopatch -p1
# RPM runs the unit tests and records their results through Surefire.
%pom_remove_plugin :maven-surefire-report-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-source-plugin
# The selected module tests use no external database or server properties.
%pom_remove_plugin org.kuali.maven.plugins:properties-maven-plugin
%mvn_package :org.eclipse.persistence.parent %name
%mvn_package :org.eclipse.persistence.bom %name
%mvn_package :org.eclipse.persistence.dependencies %name
%mvn_package :org.eclipse.persistence.tests.bom %name
%mvn_package :org.eclipse.persistence.project %name
%mvn_package :org.eclipse.persistence.core core
%mvn_package :org.eclipse.persistence.jpa jpa
%mvn_package :org.eclipse.persistence.jpa.jpql jpql
%mvn_package :org.eclipse.persistence.json json
%mvn_package :org.eclipse.persistence.jpa.modelgen.processor modelgen
%mvn_package :org.eclipse.persistence.moxy moxy
%mvn_package :org.eclipse.persistence.oxm.test __noinstall

%build
revision="$(git get-tar-commit-id < %SOURCE0)"
test "${#revision}" -eq 40
%mvn_build -s -j -- -P '!no-deploy' \
    -Dmaven.buildNumber.revisionOnScmFailure="$revision"

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.md NOTICE.md

%files core -f .mfiles-core

%files jpa -f .mfiles-jpa

%files jpql -f .mfiles-jpql

%files json -f .mfiles-json

%files modelgen -f .mfiles-modelgen

%files moxy -f .mfiles-moxy

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 5.0.2-alt1
- New version.

* Thu Oct 08 2020 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_8jpp8
- fixed build with new java

* Mon May 27 2019 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_7jpp8
- new version

* Mon Feb 04 2019 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_5jpp8
- java update

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_4jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_3jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_2jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_1jpp8
- new version

* Fri Nov 25 2016 Igor Vlasenko <viy@altlinux.ru> 2.5.2-alt1_2jpp8
- new version

* Fri Feb 05 2016 Igor Vlasenko <viy@altlinux.ru> 2.4.2-alt1_10jpp8
- java 8 mass update

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt2_2jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt2_1jpp7
- NMU rebuild to move poms and fragments

* Wed Sep 12 2012 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt1_1jpp7
- new release
