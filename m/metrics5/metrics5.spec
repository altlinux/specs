%define _unpackaged_files_terminate_build 1

Name: metrics5
Version: 5.0.8
Release: alt1

Summary: Dropwizard Metrics 5 instrumentation and reporting
License: Apache-2.0
Group: Development/Java
URL: https://metrics.dropwizard.io/
VCS: https://github.com/dropwizard/metrics.git
BuildArch: noarch

Source0: %name-%version.tar
Patch1: 0001-Run-HTTP-client-metric-assertions-against-loopback.patch
Patch2: 0002-Test-JCache-gauges-with-standard-JMX-statistics.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-surefire
BuildRequires: maven-surefire-plugin
BuildRequires: maven-surefire-provider-junit5
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-simple)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson.core:jackson-core)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)

BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(ch.qos.logback:logback-core)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires: mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires: mvn(javax.cache:cache-api)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires: mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires: mvn(org.apache.httpcomponents:httpasyncclient)
BuildRequires: mvn(org.apache.httpcomponents:httpclient)
BuildRequires: mvn(org.apache.httpcomponents:httpcore)
BuildRequires: mvn(org.apache.httpcomponents:httpcore-nio)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(org.eclipse.jetty.ee10:jetty-ee10-servlet)
BuildRequires: mvn(org.eclipse.jetty:jetty-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty.ee10:jetty-ee10-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty.ee11:jetty-ee11-bom:pom:)
BuildRequires: mvn(org.eclipse.jetty.ee11:jetty-ee11-servlet)
BuildRequires: mvn(org.eclipse.jetty:jetty-http)
BuildRequires: mvn(org.eclipse.jetty:jetty-client)
BuildRequires: mvn(org.eclipse.jetty:jetty-io)
BuildRequires: mvn(org.eclipse.jetty:jetty-server)
BuildRequires: mvn(org.eclipse.jetty:jetty-util)
BuildRequires: mvn(org.glassfish.jersey.core:jersey-server)
BuildRequires: mvn(org.glassfish.jersey:jersey-bom:pom:)

%description
Metrics provides JVM and application measurements, integrations, and reporting backends.

%package -n metrics5-bom
Summary: Metrics5 BOM
Group: Development/Java

%description -n metrics5-bom
Metrics5 BOM.

%package -n metrics5-annotation
Summary: Annotations for Metrics5
Group: Development/Java

%description -n metrics5-annotation
Annotations for Metrics5 .

%package -n metrics5-collectd
Summary: Collectd reporter for Metrics 5
Group: Development/Java

%description -n metrics5-collectd
Reports measurements to Collectd over its network protocol.

%package -n metrics5-caffeine3
Summary: Metrics Integration for Caffeine 3.x
Group: Development/Java

%description -n metrics5-caffeine3
Metrics Integration for Caffeine 3.x.

%package -n metrics5-core
Summary: Metrics5 Core
Group: Development/Java

%description -n metrics5-core
Metrics5 Core.

%package -n metrics5-influxdb
Summary: InfluxDB integration for Metrics5
Group: Development/Java

%description -n metrics5-influxdb
InfluxDB integration for Metrics5 .

%package -n metrics5-healthchecks
Summary: Metrics5 Health Checks
Group: Development/Java

%description -n metrics5-healthchecks
Metrics5 Health Checks.

%package -n metrics5-httpclient
Summary: Metrics Integration for Apache HttpClient
Group: Development/Java

%description -n metrics5-httpclient
Metrics Integration for Apache HttpClient.

%package -n metrics5-httpclient5
Summary: Metrics Integration for Apache HttpClient 5.x
Group: Development/Java

%description -n metrics5-httpclient5
Metrics Integration for Apache HttpClient 5.x.

%package -n metrics5-httpasyncclient
Summary: Metrics Integration for Apache HttpAsyncClient
Group: Development/Java

%description -n metrics5-httpasyncclient
Metrics Integration for Apache HttpAsyncClient.

%package -n metrics5-jackson3
Summary: Jackson 3 Integration for Metrics
Group: Development/Java

%description -n metrics5-jackson3
Jackson 3 Integration for Metrics.

%package -n metrics5-jakarta-servlet6
Summary: Metrics Integration for Jakarta Servlets 6.x
Group: Development/Java

%description -n metrics5-jakarta-servlet6
Metrics Integration for Jakarta Servlets 6.x.

%package -n metrics5-jcache
Summary: Metrics Integration for JCache
Group: Development/Java

%description -n metrics5-jcache
Metrics Integration for JCache.

%package -n metrics5-jersey40
Summary: Metrics Integration for Jersey 4.0.x
Group: Development/Java

%description -n metrics5-jersey40
Metrics Integration for Jersey 4.0.x.

%package -n metrics5-json
Summary: Jackson Integration for Metrics5
Group: Development/Java

%description -n metrics5-json
Jackson Integration for Metrics5 .

%package -n metrics5-jvm
Summary: JVM Integration for Metrics5
Group: Development/Java

%description -n metrics5-jvm
JVM Integration for Metrics5 .

%package -n metrics5-log4j2
Summary: Metrics Integration for Log4j 2.x
Group: Development/Java

%description -n metrics5-log4j2
Metrics Integration for Log4j 2.x.

%package -n metrics5-logback16
Summary: Metrics Integration for Logback 1.6.x
Group: Development/Java

%description -n metrics5-logback16
Metrics Integration for Logback 1.6.x.

%package -n metrics5-servlet
Summary: Metrics Integration for Servlets
Group: Development/Java

%description -n metrics5-servlet
Metrics Integration for Servlets.

%package -n metrics5-jmx
Summary: Metrics Integration with JMX
Group: Development/Java

%description -n metrics5-jmx
Metrics Integration with JMX.

%package -n metrics5-legacy-adapter
Summary: Metrics5 Adapter to Metrics 3/4 API
Group: Development/Java

%description -n metrics5-legacy-adapter
Metrics5 Adapter to Metrics 3/4 API.

%package -n metrics5-legacy-adapter-healthchecks
Summary: Metrics5 Health Checks Adapter to Metrics 3/4 API
Group: Development/Java

%description -n metrics5-legacy-adapter-healthchecks
Metrics5 Health Checks Adapter to Metrics 3/4 API.

%package -n metrics5-jetty12
Summary: Metrics Integration for Jetty 12.x and higher
Group: Development/Java

%description -n metrics5-jetty12
Metrics Integration for Jetty 12.x and higher.

%package -n metrics5-jetty12-ee10
Summary: Metrics Integration for Jetty 12.x and higher with Jakarta EE 10
Group: Development/Java

%description -n metrics5-jetty12-ee10
Metrics Integration for Jetty 12.x and higher with Jakarta EE 10.

%package -n metrics5-jetty12-ee11
Summary: Metrics Integration for Jetty 12.x and higher with Jakarta EE 11
Group: Development/Java

%description -n metrics5-jetty12-ee11
Metrics Integration for Jetty 12.x and higher with Jakarta EE 11.

%package -n metrics5-javadoc
Summary: API documentation for Metrics5
Group: Development/Java

%description -n metrics5-javadoc
API documentation for the genuine Metrics5 modules built in this stage.

%prep
%setup
%autopatch -p1

%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-project-info-reports-plugin
%pom_remove_plugin :maven-source-plugin

# External Sphinx publishing is documentation-only. Independent API docs stay.
%pom_disable_module docs

# The Collectd integration test needs the unpackaged jcollectd receiver.
%pom_remove_dep com.hardis.collectd:jcollectd metrics-collectd
rm metrics-collectd/src/test/java/io/dropwizard/metrics5/collectd/\
{CollectdReporterTest,Receiver}.java

# Keep the integrations that build against the current Sisyphus APIs.
# Older Jetty, Jersey, Logback and Jakarta Servlet APIs are unavailable.
# The Graphite, profiler, Ehcache 2 and Jdbi integrations need providers
# that are absent from this build.
%pom_disable_module metrics-benchmarks
%pom_disable_module metrics-ehcache
%pom_disable_module metrics-graphite
%pom_disable_module metrics-jakarta-servlet
%pom_disable_module metrics-jakarta-servlets
%pom_disable_module metrics-jcstress
%pom_disable_module metrics-jdbi3
%pom_disable_module metrics-jersey2
%pom_disable_module metrics-jersey3
%pom_disable_module metrics-jersey31
%pom_disable_module metrics-jetty10
%pom_disable_module metrics-jetty11
%pom_disable_module metrics-logback13
%pom_disable_module metrics-logback14
%pom_disable_module metrics-logback15
%pom_disable_module metrics-servlets

# The Jersey test harness and its in-memory provider are unavailable.
%pom_remove_dep org.glassfish.jersey.inject:jersey-hk2 metrics-jersey40
%pom_remove_dep org.glassfish.jersey.core:jersey-client metrics-jersey40
%pom_remove_dep :jersey-test-framework-provider-inmemory metrics-jersey40
%pom_remove_dep :jersey-test-framework-core metrics-jersey40
jersey_tests=metrics-jersey40/src/test/java/io/dropwizard/metrics5/jersey40
rm "$jersey_tests"/Singleton*JerseyTest.java
rm "$jersey_tests"/CustomReservoirImplementationTest.java

# Use the standard JMX statistics beans directly in the JCache test.
%pom_remove_dep org.ehcache:ehcache metrics-jcache
%pom_remove_dep javax.xml.bind:jaxb-api metrics-jcache
%pom_remove_dep org.glassfish.jaxb:jaxb-runtime metrics-jcache
%pom_remove_dep javax.activation:activation metrics-jcache
%pom_add_dep org.mockito:mockito-core::test metrics-jcache

%mvn_package ":::*?:" __noinstall
%mvn_file "io.dropwizard.metrics5:{*}" metrics5/@1
# Sisyphus HttpClient 4 omits this runtime dependency from its POM.
%pom_add_dep commons-logging:commons-logging metrics-httpclient
%pom_add_dep commons-logging:commons-logging metrics-httpasyncclient

%mvn_package io.dropwizard.metrics5:metrics-parent %name
%mvn_package io.dropwizard.metrics5:metrics-bom metrics5-bom
%mvn_package io.dropwizard.metrics5:metrics-annotation metrics5-annotation
%mvn_package io.dropwizard.metrics5:metrics-caffeine3 metrics5-caffeine3
%mvn_package io.dropwizard.metrics5:metrics-core metrics5-core
%mvn_package io.dropwizard.metrics5:metrics-collectd metrics5-collectd
%mvn_package io.dropwizard.metrics5:metrics-influxdb metrics5-influxdb
%mvn_package io.dropwizard.metrics5:metrics-healthchecks metrics5-healthchecks
%mvn_package io.dropwizard.metrics5:metrics-httpclient metrics5-httpclient
%mvn_package io.dropwizard.metrics5:metrics-httpclient5 metrics5-httpclient5
%mvn_package io.dropwizard.metrics5:metrics-httpasyncclient metrics5-httpasyncclient
%mvn_package io.dropwizard.metrics5:metrics-jackson3 metrics5-jackson3
%mvn_package io.dropwizard.metrics5:metrics-jakarta-servlet6 metrics5-jakarta-servlet6
%mvn_package io.dropwizard.metrics5:metrics-jcache metrics5-jcache
%mvn_package io.dropwizard.metrics5:metrics-jersey40 metrics5-jersey40
%mvn_package io.dropwizard.metrics5:metrics-json metrics5-json
%mvn_package io.dropwizard.metrics5:metrics-jvm metrics5-jvm
%mvn_package io.dropwizard.metrics5:metrics-log4j2 metrics5-log4j2
%mvn_package io.dropwizard.metrics5:metrics-logback16 metrics5-logback16
%mvn_package io.dropwizard.metrics5:metrics-servlet metrics5-servlet
%mvn_package io.dropwizard.metrics5:metrics-jmx metrics5-jmx
%mvn_package io.dropwizard.metrics5:metrics-legacy-adapter metrics5-legacy-adapter
%mvn_package io.dropwizard.metrics5:metrics-legacy-adapter-healthchecks metrics5-legacy-adapter-healthchecks
%mvn_package io.dropwizard.metrics5:metrics-jetty12 metrics5-jetty12
%mvn_package io.dropwizard.metrics5:metrics-jetty12-ee10 metrics5-jetty12-ee10
%mvn_package io.dropwizard.metrics5:metrics-jetty12-ee11 metrics5-jetty12-ee11

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%files -n metrics5-bom -f .mfiles-metrics5-bom

%files -n metrics5-annotation -f .mfiles-metrics5-annotation

%files -n metrics5-caffeine3 -f .mfiles-metrics5-caffeine3

%files -n metrics5-collectd -f .mfiles-metrics5-collectd

%files -n metrics5-core -f .mfiles-metrics5-core
%doc LICENSE README.md SECURITY.md

%files -n metrics5-influxdb -f .mfiles-metrics5-influxdb

%files -n metrics5-healthchecks -f .mfiles-metrics5-healthchecks

%files -n metrics5-httpclient -f .mfiles-metrics5-httpclient

%files -n metrics5-httpclient5 -f .mfiles-metrics5-httpclient5

%files -n metrics5-httpasyncclient -f .mfiles-metrics5-httpasyncclient

%files -n metrics5-jackson3 -f .mfiles-metrics5-jackson3

%files -n metrics5-jakarta-servlet6 -f .mfiles-metrics5-jakarta-servlet6

%files -n metrics5-jcache -f .mfiles-metrics5-jcache

%files -n metrics5-jersey40 -f .mfiles-metrics5-jersey40

%files -n metrics5-json -f .mfiles-metrics5-json

%files -n metrics5-jvm -f .mfiles-metrics5-jvm

%files -n metrics5-log4j2 -f .mfiles-metrics5-log4j2

%files -n metrics5-logback16 -f .mfiles-metrics5-logback16

%files -n metrics5-servlet -f .mfiles-metrics5-servlet

%files -n metrics5-jmx -f .mfiles-metrics5-jmx

%files -n metrics5-legacy-adapter -f .mfiles-metrics5-legacy-adapter

%files -n metrics5-legacy-adapter-healthchecks -f .mfiles-metrics5-legacy-adapter-healthchecks

%files -n metrics5-jetty12 -f .mfiles-metrics5-jetty12

%files -n metrics5-jetty12-ee10 -f .mfiles-metrics5-jetty12-ee10

%files -n metrics5-jetty12-ee11 -f .mfiles-metrics5-jetty12-ee11

%files -n metrics5-javadoc -f .mfiles-javadoc

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 5.0.8-alt1
- Initial build for ALT.
