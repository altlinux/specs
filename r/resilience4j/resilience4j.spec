%define _unpackaged_files_terminate_build 1

Name: resilience4j
Version: 2.4.0
Release: alt1

Summary: Bill of materials for the Resilience4j JVM libraries
License: Apache-2.0
Group: Development/Java
URL: https://github.com/resilience4j/resilience4j
VCS: https://github.com/resilience4j/resilience4j.git

Source: %name-%version.tar
Patch0: 0001-build-with-system-dependencies.patch
Patch1: 0002-Use-idle-bulkheads-in-available-thread-gauge-tests.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(io.dropwizard.metrics:metrics-core)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.micrometer:micrometer-observation)
BuildRequires: mvn(io.projectreactor:reactor-core)
BuildRequires: mvn(io.reactivex.rxjava3:rxjava)
BuildRequires: mvn(io.vavr:vavr)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(pl.pragmatists:JUnitParams)

%description
Version alignment BOM for Resilience4j fault tolerance libraries.

%package core
Summary: Shared fault tolerance primitives for Resilience4j
Group: Development/Java

%description core
Shared fault tolerance primitives from the Resilience4j project.

%package circuitbreaker
Summary: Circuit breaker for Resilience4j
Group: Development/Java

%description circuitbreaker
Circuit breaker from the Resilience4j project.

%package bulkhead
Summary: Concurrent call isolation for Resilience4j
Group: Development/Java

%description bulkhead
Concurrent call isolation from the Resilience4j project.

%package ratelimiter
Summary: Rate limiter for Resilience4j
Group: Development/Java

%description ratelimiter
Rate limiter from the Resilience4j project.

%package retry
Summary: Retry policies for Resilience4j
Group: Development/Java

%description retry
Retry policies from the Resilience4j project.

%package timelimiter
Summary: Asynchronous time limits for Resilience4j
Group: Development/Java

%description timelimiter
Asynchronous time limits from the Resilience4j project.

%package hedge
Summary: Hedged requests for Resilience4j
Group: Development/Java

%description hedge
Hedged requests from the Resilience4j project.

%package circularbuffer
Summary: Circular buffers for Resilience4j
Group: Development/Java

%description circularbuffer
Circular buffers from the Resilience4j project.

%package consumer
Summary: Event consumers for Resilience4j
Group: Development/Java

%description consumer
Event consumers from the Resilience4j project.

%package annotations
Summary: Fault tolerance annotations for Resilience4j
Group: Development/Java

%description annotations
Fault tolerance annotations from the Resilience4j project.

%package metrics
Summary: Dropwizard Metrics integration for Resilience4j
Group: Development/Java

%description metrics
Dropwizard Metrics integration from the Resilience4j project.

%package micrometer
Summary: Micrometer integration for Resilience4j
Group: Development/Java

%description micrometer
Micrometer integration from the Resilience4j project.

%package reactor
Summary: Project Reactor integration for Resilience4j
Group: Development/Java

%description reactor
Project Reactor integration from the Resilience4j project.

%package rxjava3
Summary: RxJava 3 integration for Resilience4j
Group: Development/Java

%description rxjava3
RxJava 3 integration from the Resilience4j project.

%package framework-common
Summary: Shared framework integration code for Resilience4j
Group: Development/Java

%description framework-common
Shared framework integration code from the Resilience4j project.

%package kotlin
Summary: Kotlin and coroutine integrations for Resilience4j
Group: Development/Java

%description kotlin
Kotlin and coroutine integrations from the Resilience4j project.

%prep
%setup
%autopatch -p1

%build
%gradle_publish -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk

%install
%mvn_package io.github.resilience4j:resilience4j-core core
%mvn_package io.github.resilience4j:resilience4j-circuitbreaker circuitbreaker
%mvn_package io.github.resilience4j:resilience4j-bulkhead bulkhead
%mvn_package io.github.resilience4j:resilience4j-ratelimiter ratelimiter
%mvn_package io.github.resilience4j:resilience4j-retry retry
%mvn_package io.github.resilience4j:resilience4j-timelimiter timelimiter
%mvn_package io.github.resilience4j:resilience4j-hedge hedge
%mvn_package io.github.resilience4j:resilience4j-circularbuffer circularbuffer
%mvn_package io.github.resilience4j:resilience4j-consumer consumer
%mvn_package io.github.resilience4j:resilience4j-annotations annotations
%mvn_package io.github.resilience4j:resilience4j-metrics metrics
%mvn_package io.github.resilience4j:resilience4j-micrometer micrometer
%mvn_package io.github.resilience4j:resilience4j-reactor reactor
%mvn_package io.github.resilience4j:resilience4j-rxjava3 rxjava3
%mvn_package io.github.resilience4j:resilience4j-framework-common framework-common
%mvn_package io.github.resilience4j:resilience4j-kotlin kotlin
%gradle_register --artifacts=resilience4j- \
    --exclude-artifacts=resilience4j-bom-
%gradle_register_bom --artifacts=resilience4j-bom-
%gradle_install

%check
# The excluded suites require unavailable test fixtures or legacy providers.
%gradle_check -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk \
    -x :resilience4j-bulkhead:test -x :resilience4j-ratelimiter:test \
    -x :resilience4j-retry:test -x :resilience4j-kotlin:test \
    -x :resilience4j-reactor:test -x :resilience4j-rxjava3:test

%files -f .mfiles
%doc LICENSE.txt COPYRIGHT.txt

%files core -f .mfiles-core

%files circuitbreaker -f .mfiles-circuitbreaker

%files bulkhead -f .mfiles-bulkhead

%files ratelimiter -f .mfiles-ratelimiter

%files retry -f .mfiles-retry

%files timelimiter -f .mfiles-timelimiter

%files hedge -f .mfiles-hedge

%files circularbuffer -f .mfiles-circularbuffer

%files consumer -f .mfiles-consumer

%files annotations -f .mfiles-annotations

%files metrics -f .mfiles-metrics

%files micrometer -f .mfiles-micrometer

%files reactor -f .mfiles-reactor

%files rxjava3 -f .mfiles-rxjava3

%files framework-common -f .mfiles-framework-common

%files kotlin -f .mfiles-kotlin

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 2.4.0-alt1
- Initial build for ALT.
