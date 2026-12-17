Name:           resteasy
Version:        7.0.7
Release:        alt1

Summary:        Framework for RESTful Web services and Java applications
License:        Apache-2.0
Group:          Development/Java
URL:            http://resteasy.jboss.org/

Source0:        %name-%version.tar

Patch0:         0001-Use-the-system-JBoss-Logging-annotations-module.patch
Patch1:         0002-Resolve-Commons-Logging-for-the-system-HttpClient.patch

BuildArch:      noarch

BuildRequires(pre): rpm-macros-java
BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api)
BuildRequires:  tomcat10-servlet-6.0-api
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(io.smallrye:jandex)
BuildRequires:  mvn(org.eclipse.angus:angus-activation)
BuildRequires:  mvn(org.jboss.resteasy:resteasy-tracing-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.httpcomponents:httpasyncclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore-nio)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.fasterxml.jackson.jakarta.rs:jackson-jakarta-rs-base)
BuildRequires:  mvn(com.fasterxml.jackson.jakarta.rs:jackson-jakarta-rs-json-provider)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jakarta-xmlbind-annotations)
BuildRequires:  mvn(com.github.java-json-tools:json-patch)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-clean-plugin)
BuildRequires:  mvn(org.jboss.logmanager:jboss-logmanager)
BuildRequires:  mvn(org.junit:junit-bom:pom:)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)

%description
%global desc \
RESTEasy contains a JBoss project that provides frameworks to help\
build RESTful Web Services and RESTful Java applications. It is a fully\
certified and portable implementation of the JAX-RS specification.
%{desc}
%global extdesc %{desc}\
\
This package contains

%package -n     pki-%{name}
Group: Development/Java
Summary:        Framework for RESTful Web services and Java applications
Obsoletes:      %{name} < %{version}-%{release}
Conflicts:      %{name} < %{version}-%{release}
Provides:       %{name} = %{version}-%{release}

Requires:       resteasy-client = %{version}-%{release}
Requires:       resteasy-core = %{version}-%{release}
Requires:       resteasy-jackson2-provider = %{version}-%{release}
Requires:       pki-%name-servlet-initializer

# subpackages removed in fedora 32
Obsoletes:      %{name}-fastinfoset-provider < 3.0.26-1
Obsoletes:      %{name}-jackson-provider < 3.0.26-1
Obsoletes:      %{name}-jettison-provider < 3.0.26-1
Obsoletes:      %{name}-json-p-provider < 3.0.26-1
Obsoletes:      %{name}-multipart-provider < 3.0.26-1
Obsoletes:      %{name}-netty3 < 3.0.26-1
Obsoletes:      %{name}-optional < 3.0.26-1
Obsoletes:      %{name}-test < 3.0.26-1
Obsoletes:      %{name}-validator-provider-11 < 3.0.26-1
Obsoletes:      %{name}-yaml-provider < 3.0.26-1

%description -n pki-%{name}
%{desc}

%package -n     pki-%{name}-core
Group: Development/Java
Summary:        Core modules for %{name}
Obsoletes:      resteasy-jaxrs-api < 3.0.7
Obsoletes:      %{name}-core < %{version}-%{release}
Conflicts:      %{name}-core < %{version}-%{release}
Provides:       %{name}-core = %{version}-%{release}

%description -n pki-%{name}-core
%{extdesc} %{summary}.

%package -n     pki-%{name}-jackson2-provider
Group: Development/Java
Summary:        Module jackson2-provider for %{name}
Obsoletes:      %{name}-jackson2-provider < %{version}-%{release}
Conflicts:      %{name}-jackson2-provider < %{version}-%{release}
Provides:       %{name}-jackson2-provider = %{version}-%{release}

%description -n pki-%{name}-jackson2-provider
%{extdesc} %{summary}.

%package -n     pki-%{name}-client
Group: Development/Java
Summary:        Client for %{name}
Obsoletes:      %{name}-client < %{version}-%{release}
Conflicts:      %{name}-client < %{version}-%{release}
Provides:       %{name}-client = %{version}-%{release}

%description -n pki-%{name}-client
%{extdesc} %{summary}.

%package -n pki-%name-servlet-initializer
Group: Development/Java
Summary: %name Servlet Initializer

%description -n pki-%name-servlet-initializer
%extdesc %summary.

%package -n pki-%name-jdk-http
Summary: JDK HTTP server adapter for RESTEasy
Group: Development/Java

%description -n pki-%name-jdk-http
JDK HTTP server adapter for RESTEasy.

%prep
%setup
%autopatch -p1

# The system HttpClient POM declares Commons Logging as provided.
%pom_add_dep commons-logging:commons-logging resteasy-client

# Keep the accepted runtime scope and the JDK HTTP adapter.
%pom_disable_module security
%pom_disable_module resteasy-links
%pom_disable_module resteasy-jsapi
%pom_disable_module resteasy-cdi
%pom_disable_module resteasy-stats
%pom_disable_module resteasy-rxjava2
%pom_disable_module resteasy-reactor
%pom_disable_module resteasy-client-utils
%pom_disable_module resteasy-wadl
%pom_disable_module resteasy-wadl-undertow-connector
%pom_disable_module wildfly/resteasy-feature-pack
%pom_disable_module wildfly/resteasy-channel
%pom_disable_module resteasy-bom
%pom_disable_module testsuite
%pom_disable_module jaxb providers
%pom_disable_module fastinfoset providers
%pom_disable_module json-p-ee7 providers
%pom_disable_module json-binding providers
%pom_disable_module resteasy-atom providers
%pom_disable_module multipart providers
%pom_disable_module resteasy-html providers
%pom_disable_module resteasy-validator-provider providers
%pom_disable_module embedded-server-tests server-adapters
%pom_disable_module server-adapter-test-base server-adapters
%pom_disable_module resteasy-undertow server-adapters
%pom_disable_module resteasy-undertow-cdi server-adapters

# These imported BOMs are only used by unselected integrations or tests.
%pom_remove_dep org.jboss.arquillian:arquillian-bom server-adapters
%pom_remove_dep io.smallrye.common:smallrye-common-bom \
    resteasy-dependencies-bom
%pom_remove_dep io.projectreactor:reactor-bom resteasy-dependencies-bom

# No selected unit test uses these optional WildFly and Reactor utilities.
%pom_remove_dep org.wildfly.common:wildfly-common resteasy-core
%pom_remove_dep io.projectreactor:reactor-test resteasy-core

# Older system logging processors declare BasicLogger as provided.
%pom_xpath_inject "pom:project//pom:annotationProcessorPaths" '
<path>
  <groupId>org.jboss.logging</groupId>
  <artifactId>jboss-logging</artifactId>
  <version>${version.org.jboss.logging.jboss-logging}</version>
</path>'

# Preserve generation helpers; omit contributor style and coverage tooling.
%pom_remove_plugin com.atlassian.maven.plugins:clover-maven-plugin .
%pom_remove_plugin com.atlassian.maven.plugins:clover-maven-plugin resteasy-core-spi
%pom_remove_plugin com.atlassian.maven.plugins:clover-maven-plugin resteasy-core
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin
%pom_remove_plugin org.apache.maven.plugins:maven-enforcer-plugin
%pom_remove_plugin net.revelc.code.formatter:formatter-maven-plugin
%pom_remove_plugin net.revelc.code:impsort-maven-plugin

%mvn_package org.jboss.resteasy:resteasy-jaxrs-all main
%mvn_package org.jboss.resteasy:resteasy-dependencies main
%mvn_package org.jboss.resteasy:resteasy-core-spi core
%mvn_package org.jboss.resteasy:resteasy-core core
%mvn_package org.jboss.resteasy:resteasy-client-api client
%mvn_package org.jboss.resteasy:resteasy-client client
%mvn_package org.jboss.resteasy:providers-pom main
%mvn_package org.jboss.resteasy:resteasy-jackson2-provider jackson2-provider
%mvn_package org.jboss.resteasy:resteasy-servlet-initializer servlet-initializer
%mvn_package org.jboss.resteasy:resteasy-http-adapter-pom main
%mvn_package org.jboss.resteasy:resteasy-jdk-http jdk-http

%build
%mvn_build -j -s -- -Dmaven.source.skip=true

%install
%mvn_install

%files -n pki-%name -f .mfiles-main
%doc LICENSE

%files -n pki-%name-core -f .mfiles-core

%files -n pki-%name-client -f .mfiles-client

%files -n pki-%name-jackson2-provider -f .mfiles-jackson2-provider

%files -n pki-%name-servlet-initializer -f .mfiles-servlet-initializer

%files -n pki-%name-jdk-http -f .mfiles-jdk-http

%changelog
* Wed Dec 16 2026 Ivan Khanas <xeno@altlinux.org> 7.0.7-alt1
- New version.
- Fix CVE-2020-25633.
- Fix CVE-2021-20289.
- Fix CVE-2023-0482.
- Fix CVE-2026-17615.
- Fix CVE-2026-89058.
- Fix CVE-2026-89059.
- Fix CVE-2026-120971.

* Wed Jan 28 2026 Stanislav Levin <slev@altlinux.org> 3.0.26-alt4
- Rebuilt with support and migration for tomcat10 and jakarta ee.

* Tue Jan 20 2026 Evgeniy Serov <scala@altlinux.org> 3.0.26-alt3
- Updated for compatibility with the new jaxb api.

* Fri Mar 07 2025 Stanislav Levin <slev@altlinux.org> 3.0.26-alt2_17jpp11
- Packaged servlet-initializer.

* Tue Apr 18 2023 Igor Vlasenko <viy@altlinux.org> 3.0.26-alt1_17jpp11
- update

* Thu May 26 2022 Igor Vlasenko <viy@altlinux.org> 3.0.26-alt1_15jpp11
- fc update

* Thu Jun 10 2021 Igor Vlasenko <viy@altlinux.org> 3.0.26-alt1_7jpp11
- fc34 update

* Tue Jun 01 2021 Igor Vlasenko <viy@altlinux.org> 3.0.26-alt1_5jpp11
- update

* Wed May 12 2021 Igor Vlasenko <viy@altlinux.org> 3.0.26-alt1_2jpp8
- new version

* Sun May 26 2019 Igor Vlasenko <viy@altlinux.ru> 3.0.19-alt1_9jpp8
- new version

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 3.0.19-alt1_7jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 3.0.19-alt1_6jpp8
- fc27 update

* Wed Oct 18 2017 Igor Vlasenko <viy@altlinux.ru> 3.0.19-alt1_5jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 3.0.6-alt1_11jpp8
- new fc release

* Wed Feb 10 2016 Igor Vlasenko <viy@altlinux.ru> 3.0.6-alt1_9jpp8
- new version

* Sat Aug 02 2014 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt3_12jpp7
- new release

* Thu Feb 14 2013 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt3_9jpp7
- fixed build with new cdc - added BR: weld-parent

* Thu Sep 20 2012 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt2_9jpp7
- fixed build

* Sun Sep 16 2012 Igor Vlasenko <viy@altlinux.ru> 2.3.2-alt1_9jpp7
- new version

