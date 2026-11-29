Name: rsocket-java
Version: 1.1.5
Release: alt1

Summary: Reactive Streams protocol for asynchronous messaging
License: Apache-2.0
Group: Development/Java
URL: https://github.com/rsocket/rsocket-java
VCS: https://github.com/rsocket/rsocket-java.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-RSocket-libraries-and-the-BOM-offline-with-xgr.patch
Patch1: 0002-Use-the-installed-JCTools-queue-in-RSocket.patch
Patch2: 0003-Use-the-public-unsupported-operation-exception-in-RS.patch
Patch3: 0004-Use-JSpecify-nullability-with-current-Micrometer.patch
Patch4: 0005-Check-reconnect-setup-buffers-after-closing-the-conn.patch
Patch5: 0006-Build-the-RSocket-TLS-tests-with-Reactor-Netty-proto.patch
Patch6: 0007-Allow-more-time-for-secure-WebSocket-transport-tests.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.micrometer:micrometer-tracing)
BuildRequires: mvn(io.netty:netty-buffer)
BuildRequires: mvn(io.projectreactor:reactor-core)
BuildRequires: mvn(io.projectreactor:reactor-test)
BuildRequires: mvn(io.projectreactor.netty:reactor-netty-core)
BuildRequires: mvn(io.projectreactor.netty:reactor-netty-http)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires: mvn(org.hdrhistogram:HdrHistogram)
BuildRequires: mvn(org.jctools:jctools-core)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)
BuildRequires: mvn(org.slf4j:slf4j-api)

%description
RSocket is a binary protocol for bidirectional Reactive Streams messaging.
This package supplies the Maven bill of materials for the Java libraries.

%package core
Summary: RSocket protocol implementation
Group: Development/Java

%description core
Core framing, connection management and request handling for RSocket.

%package load-balancer
Summary: RSocket client-side load balancing
Group: Development/Java

%description load-balancer
Client-side selection and management of RSocket connections.

%package micrometer
Summary: Micrometer instrumentation for RSocket
Group: Development/Java

%description micrometer
RSocket observation and tracing support for Micrometer.

%package test
Summary: Test utilities for RSocket
Group: Development/Java

%description test
Shared test fixtures for RSocket implementations.

%package transport-local
Summary: In-process transport for RSocket
Group: Development/Java

%description transport-local
Local connections between RSocket peers in the same Java process.

%package transport-netty
Summary: Reactor Netty transport for RSocket
Group: Development/Java

%description transport-netty
TCP and WebSocket transports implemented on Reactor Netty.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%mvn_package :rsocket-bom %name
%mvn_package :rsocket-core core
%mvn_package :rsocket-load-balancer load-balancer
%mvn_package :rsocket-micrometer micrometer
%mvn_package :rsocket-test test
%mvn_package :rsocket-transport-local transport-local
%mvn_package :rsocket-transport-netty transport-netty
%gradle_register --artifacts=rsocket-
%gradle_register_bom --artifacts=rsocket-bom
%gradle_install

%check
%gradle_check

%files -f .mfiles-%name
%doc LICENSE NOTICE

%files core -f .mfiles-core

%files load-balancer -f .mfiles-load-balancer

%files micrometer -f .mfiles-micrometer

%files test -f .mfiles-test

%files transport-local -f .mfiles-transport-local

%files transport-netty -f .mfiles-transport-netty

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.1.5-alt1
- Initial build for ALT.
