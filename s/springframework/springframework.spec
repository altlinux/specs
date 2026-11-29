%define _unpackaged_files_terminate_build 1

Name: springframework
Version: 7.0.11
Release: alt1

Summary: Spring Java Application Framework
License: Apache-2.0
Group: Development/Java
URL: https://spring.io/projects/spring-framework
VCS: https://github.com/spring-projects/spring-framework.git

Source0: %name-%version.tar
Source1: 0026-limit-i586-gradle-heap.patch
Patch1: 0001-disable-build-scans.patch
Patch2: 0002-omit-dokka.patch
Patch3: 0003-omit-javaformat.patch
Patch4: 0004-use-system-gradle-plugins.patch
Patch5: 0005-publish-bom-coordinates.patch
Patch6: 0006-disable-jmh.patch
Patch7: 0007-omit-nullaway.patch
Patch8: 0008-omit-antora.patch
Patch9: 0009-use-spotbugs-annotations.patch
Patch10: 0010-declare-xjc-for-offline-tests.patch
Patch11: 0011-generate-javadoc-offline.patch
Patch12: 0012-restore-junit-api-guardian.patch
Patch13: 0013-select-kotlin-serialization-jvm.patch
Patch14: 0014-support-openpdf-3.patch
Patch15: 0015-use-junit-5-extension-store.patch
Patch16: 0016-build-with-java-21.patch
Patch17: 0017-use-xmlunit-assertj-3.patch
Patch18: 0018-run-aop-coroutines-with-junit-5.patch
Patch19: 0019-use-jdk-rmi-connector.patch
Patch20: 0020-use-moneta-core.patch
Patch21: 0021-use-assertj-for-bean-profiles.patch
Patch22: 0022-run-context-coroutines-with-junit-5.patch
Patch23: 0023-use-system-expressly.patch
Patch24: 0024-use-beanshell-this.patch
Patch25: 0025-use-mockk-jvm.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin.plugin.serialization:org.jetbrains.kotlin.plugin.serialization.gradle.plugin:pom:)
BuildRequires: mvn(com.tngtech.archunit:archunit)
BuildRequires: mvn(org.gradle:test-retry-gradle-plugin)
BuildRequires: mvn(io.freefair.aspectj:io.freefair.aspectj.gradle.plugin:pom:)
BuildRequires: mvn(io.spring.nohttp:nohttp-gradle)
BuildRequires: mvn(com.github.bjornvester.xjc:com.github.bjornvester.xjc.gradle.plugin:pom:)
BuildRequires: mvn(com.gradleup.shadow:com.gradleup.shadow.gradle.plugin:pom:)
BuildRequires: mvn(io.micrometer:micrometer-jakarta9)
BuildRequires: mvn(io.micrometer:micrometer-observation)
BuildRequires: mvn(io.micrometer:micrometer-observation-test)
BuildRequires: mvn(io.r2dbc:r2dbc-spi)
BuildRequires: mvn(javax.cache:cache-api)
BuildRequires: mvn(org.crac:crac)
BuildRequires: mvn(org.webjars:webjars-locator-lite)
BuildRequires: mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires: mvn(com.rometools:rome)
BuildRequires: mvn(io.netty:netty-bom:pom:)
BuildRequires: mvn(io.projectreactor:reactor-bom:pom:)
BuildRequires: mvn(org.apache.commons:commons-pool2)
BuildRequires: mvn(org.apache.groovy:groovy-bom:pom:)
BuildRequires: mvn(org.apache.logging.log4j:log4j-bom:pom:)
BuildRequires: mvn(org.aspectj:aspectjweaver)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-bom:pom:)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty:jetty-reactive-httpclient)
BuildRequires: mvn(org.hibernate.orm:hibernate-core)
BuildRequires: mvn(org.hibernate.validator:hibernate-validator)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-bom:pom:)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-reactor)
BuildRequires: mvn(io.projectreactor.netty:reactor-netty-core)
BuildRequires: mvn(io.projectreactor.netty:reactor-netty-http)
BuildRequires: mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires: mvn(org.apache.groovy:groovy-templates)
BuildRequires: apache-poi-ooxml
BuildRequires: mvn(org.quartz-scheduler:quartz)
BuildRequires: mvn(org.skyscreamer:jsonassert)
BuildRequires: mvn(io.rsocket:rsocket-bom:pom:)
BuildRequires: mvn(io.rsocket:rsocket-core)
BuildRequires: mvn(io.rsocket:rsocket-transport-netty)
BuildRequires: mvn(io.smallrye.reactive:mutiny)
BuildRequires: mvn(org.apache.derby:derby)
BuildRequires: mvn(org.apache.derby:derbyclient)
BuildRequires: mvn(org.apache.derby:derbytools)
BuildRequires: mvn(org.eclipse.jetty:jetty-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty.ee11:jetty-ee11-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty.ee11:jetty-ee11-servlet)
BuildRequires: mvn(org.eclipse.jetty.ee11.websocket:jetty-ee11-websocket-jetty-server)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-csv)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-smile)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-kotlin)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-parameter-names)
BuildRequires: mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(com.github.librepdf:openpdf)
BuildRequires: mvn(com.google.protobuf:protobuf-java-util)
BuildRequires: mvn(com.h2database:h2)
BuildRequires: mvn(com.jayway.jsonpath:json-path)
BuildRequires: mvn(com.palantir.javapoet:javapoet)
BuildRequires: mvn(com.squareup.okhttp3:mockwebserver3)
BuildRequires: mvn(com.sun.xml.bind:jaxb-core)
BuildRequires: mvn(com.sun.xml.bind:jaxb-impl)
BuildRequires: mvn(com.thoughtworks.xstream:xstream)
BuildRequires: mvn(io.micrometer:context-propagation)
BuildRequires: mvn(io.projectreactor.tools:blockhound)
BuildRequires: mvn(io.reactivex.rxjava3:rxjava)
BuildRequires: mvn(io.vavr:vavr)
BuildRequires: mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires: mvn(jakarta.enterprise.concurrent:jakarta.enterprise.concurrent-api)
BuildRequires: mvn(jakarta.faces:jakarta.faces-api)
BuildRequires: mvn(jakarta.inject:jakarta.inject-tck)
BuildRequires: mvn(jakarta.jms:jakarta.jms-api)
BuildRequires: mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires: mvn(jakarta.mail:jakarta.mail-api)
BuildRequires: mvn(jakarta.resource:jakarta.resource-api)
BuildRequires: mvn(jakarta.servlet.jsp.jstl:jakarta.servlet.jsp.jstl-api)
BuildRequires: mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires: mvn(jakarta.websocket:jakarta.websocket-api)
BuildRequires: mvn(jakarta.websocket:jakarta.websocket-client-api)
BuildRequires: mvn(javax.money:money-api)
BuildRequires: mvn(jaxen:jaxen)
BuildRequires: mvn(net.sf.jopt-simple:jopt-simple)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.apache.groovy:groovy-jsr223)
BuildRequires: mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires: mvn(org.apache.httpcomponents.core5:httpcore5-reactive)
BuildRequires: mvn(org.apache.tomcat.embed:tomcat-embed-core)
BuildRequires: mvn(org.apache.tomcat:tomcat-util)
BuildRequires: mvn(org.apache.tomcat:tomcat-websocket)
BuildRequires: mvn(org.aspectj:aspectjrt)
BuildRequires: mvn(org.aspectj:aspectjtools)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.codehaus.jettison:jettison)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires: mvn(org.easymock:easymock)
BuildRequires: mvn(org.eclipse.angus:angus-mail)
BuildRequires: mvn(org.eclipse.persistence:org.eclipse.persistence.jpa)
BuildRequires: mvn(org.eclipse.jetty.websocket:jetty-websocket-jetty-client)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.graalvm.sdk:graal-sdk)
BuildRequires: mvn(org.hsqldb:hsqldb)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)
BuildRequires: mvn(org.mozilla:rhino)
BuildRequires: mvn(org.xmlunit:xmlunit-assertj3)
BuildRequires: mvn(org.xmlunit:xmlunit-matchers)
BuildRequires: mvn(org.seleniumhq.selenium:htmlunit3-driver)
BuildRequires: mvn(org.seleniumhq.selenium:selenium-java)
BuildRequires: mvn(org.yaml:snakeyaml)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-smile)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-xml)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(tools.jackson.module:jackson-module-kotlin)
BuildRequires: mvn(org.htmlunit:htmlunit)
BuildRequires: mvn(org.javamoney.moneta:moneta-core)
BuildRequires: mvn(io.mockk:mockk-jvm)
BuildRequires: mvn(org.junit.platform:junit-platform-suite)
BuildRequires: mvn(org.glassfish.expressly:expressly)

%description
Spring provides dependency injection, application contexts, resource handling,
aspect-oriented programming and integration testing for Java applications.

%package -n spring-aop
Summary: Aspect-oriented programming and proxy support
Group: Development/Java

%description -n spring-aop
Aspect-oriented programming and proxy support for the Spring Framework.

%package -n spring-aspects
Summary: AspectJ aspects for Spring applications
Group: Development/Java

%description -n spring-aspects
AspectJ aspects for Spring applications for the Spring Framework.

%package -n spring-beans
Summary: Bean factory and dependency injection
Group: Development/Java

%description -n spring-beans
Bean factory and dependency injection for the Spring Framework.

%package -n spring-context
Summary: Application contexts and component configuration
Group: Development/Java

%description -n spring-context
Application contexts and component configuration for the Spring Framework.

%package -n spring-context-indexer
Summary: Annotation processor for component indexes
Group: Development/Java

%description -n spring-context-indexer
Annotation processor for component indexes for the Spring Framework.

%package -n spring-context-support
Summary: Cache, mail, scheduler and template integrations
Group: Development/Java

%description -n spring-context-support
Cache, mail, scheduler and template integrations for the Spring Framework.

%package -n spring-core
Summary: Core utilities and resource abstractions
Group: Development/Java

%description -n spring-core
Core utilities and resource abstractions for the Spring Framework.

%package -n spring-core-test
Summary: Core utilities for testing Spring applications
Group: Development/Java

%description -n spring-core-test
Core utilities for testing Spring applications for the Spring Framework.

%package -n spring-expression
Summary: Spring Expression Language
Group: Development/Java

%description -n spring-expression
Spring Expression Language for the Spring Framework.

%package -n spring-instrument
Summary: Instrumentation agent for class transformation
Group: Development/Java

%description -n spring-instrument
Instrumentation agent for class transformation for the Spring Framework.

%package -n spring-jdbc
Summary: JDBC data access and transaction integration
Group: Development/Java

%description -n spring-jdbc
JDBC data access and transaction integration for the Spring Framework.

%package -n spring-jms
Summary: JMS messaging integration
Group: Development/Java

%description -n spring-jms
JMS messaging integration for the Spring Framework.

%package -n spring-messaging
Summary: Messages, channels and messaging annotations
Group: Development/Java

%description -n spring-messaging
Messages, channels and messaging annotations for the Spring Framework.

%package -n spring-orm
Summary: Object-relational mapping and persistence integration
Group: Development/Java

%description -n spring-orm
Object-relational mapping and persistence integration for the Spring Framework.

%package -n spring-oxm
Summary: Object-to-XML mapping abstractions
Group: Development/Java

%description -n spring-oxm
Object-to-XML mapping abstractions for the Spring Framework.

%package -n spring-r2dbc
Summary: Reactive relational database access
Group: Development/Java

%description -n spring-r2dbc
Reactive relational database access for the Spring Framework.

%package -n spring-test
Summary: TestContext and integration testing support
Group: Development/Java

%description -n spring-test
TestContext and integration testing support for the Spring Framework.

%package -n spring-tx
Summary: Transaction abstractions and management
Group: Development/Java

%description -n spring-tx
Transaction abstractions and management for the Spring Framework.

%package -n spring-web
Summary: Common HTTP and web application support
Group: Development/Java

%description -n spring-web
Common HTTP and web application support for the Spring Framework.

%package -n spring-webflux
Summary: Reactive web applications and HTTP clients
Group: Development/Java

%description -n spring-webflux
Reactive web applications and HTTP clients for the Spring Framework.

%package -n spring-webmvc
Summary: Servlet-based Model-View-Controller framework
Group: Development/Java

%description -n spring-webmvc
Servlet-based Model-View-Controller framework for the Spring Framework.

%package -n spring-websocket
Summary: WebSocket and STOMP messaging support
Group: Development/Java

%description -n spring-websocket
WebSocket and STOMP messaging support for the Spring Framework.

%package -n spring-framework-bom
Summary: Dependency management for the Spring Framework modules
Group: Development/Java

%description -n spring-framework-bom
The Spring Framework bill of materials aligns versions of its library modules.
This package contains Maven dependency-management metadata only.

%prep
%setup
%autopatch -p1

%if "%_host_cpu" == "i586"
patch -p1 -i %SOURCE1
%endif

%build
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %gradle_publish -Pversion=%version

%install
%mvn_package :spring-aop spring-aop
%mvn_package :spring-aspects spring-aspects
%mvn_package :spring-beans spring-beans
%mvn_package :spring-context spring-context
%mvn_package :spring-context-indexer spring-context-indexer
%mvn_package :spring-context-support spring-context-support
%mvn_package :spring-core spring-core
%mvn_package :spring-core-test spring-core-test
%mvn_package :spring-expression spring-expression
%mvn_package :spring-instrument spring-instrument
%mvn_package :spring-jdbc spring-jdbc
%mvn_package :spring-jms spring-jms
%mvn_package :spring-messaging spring-messaging
%mvn_package :spring-orm spring-orm
%mvn_package :spring-oxm spring-oxm
%mvn_package :spring-r2dbc spring-r2dbc
%mvn_package :spring-test spring-test
%mvn_package :spring-tx spring-tx
%mvn_package :spring-web spring-web
%mvn_package :spring-webflux spring-webflux
%mvn_package :spring-webmvc spring-webmvc
%mvn_package :spring-websocket spring-websocket
%mvn_package :spring-framework-bom spring-framework-bom
%gradle_register --artifacts=spring- \
    --exclude-artifacts=spring-framework-bom
%gradle_register_bom --artifacts=spring-framework-bom
%gradle_install

%check
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %__gradle %_xgradleflags -Pversion=%version \
    :spring-aop:check \
    :spring-beans:check \
    :spring-context:check \
    :spring-expression:check \
    :spring-orm:check \
    :framework-bom:check

%files -n spring-aop -f .mfiles-spring-aop

%files -n spring-aspects -f .mfiles-spring-aspects

%files -n spring-beans -f .mfiles-spring-beans

%files -n spring-context -f .mfiles-spring-context

%files -n spring-context-indexer -f .mfiles-spring-context-indexer

%files -n spring-context-support -f .mfiles-spring-context-support

%files -n spring-core -f .mfiles-spring-core
%doc LICENSE.txt

%files -n spring-core-test -f .mfiles-spring-core-test

%files -n spring-expression -f .mfiles-spring-expression

%files -n spring-instrument -f .mfiles-spring-instrument

%files -n spring-jdbc -f .mfiles-spring-jdbc

%files -n spring-jms -f .mfiles-spring-jms

%files -n spring-messaging -f .mfiles-spring-messaging

%files -n spring-orm -f .mfiles-spring-orm

%files -n spring-oxm -f .mfiles-spring-oxm

%files -n spring-r2dbc -f .mfiles-spring-r2dbc

%files -n spring-test -f .mfiles-spring-test

%files -n spring-tx -f .mfiles-spring-tx

%files -n spring-web -f .mfiles-spring-web

%files -n spring-webflux -f .mfiles-spring-webflux

%files -n spring-webmvc -f .mfiles-spring-webmvc

%files -n spring-websocket -f .mfiles-spring-websocket

%files -n spring-framework-bom -f .mfiles-spring-framework-bom

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 7.0.11-alt1
- New version.

* Fri Jun 01 2018 Igor Vlasenko <viy@altlinux.ru> 0:3.2.18-alt2_4jpp8
- rebuild with tomcat8

* Tue May 08 2018 Igor Vlasenko <viy@altlinux.ru> 0:3.2.18-alt1_4jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:3.2.18-alt1_3jpp8
- fc27 update

* Wed Nov 01 2017 Igor Vlasenko <viy@altlinux.ru> 0:3.2.18-alt1_2jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0:3.2.15-alt1_3jpp8
- new fc release

* Thu Feb 11 2016 Igor Vlasenko <viy@altlinux.ru> 0:3.2.15-alt1_2jpp8
- new version

* Sun Feb 07 2016 Igor Vlasenko <viy@altlinux.ru> 0:3.2.14-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Mon Apr 22 2013 Repocop Q. A. Robot <repocop@altlinux.org> 0:3.1.1-alt1_10jpp7.qa1
- NMU (by repocop). See http://www.altlinux.org/Tools/Repocop
- applied repocop fixes:
  * beehive-log-dependency-needs-epoch-x86_64 for springframework

* Thu Sep 13 2012 Igor Vlasenko <viy@altlinux.ru> 0:3.1.1-alt1_10jpp7
- first build
