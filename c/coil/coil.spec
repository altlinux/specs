%define _unpackaged_files_terminate_build 1

Name: coil
Version: 3.6.3
Release: alt1

Summary: Image loading library for Kotlin and Compose Desktop
License: Apache-2.0
Group: Development/Java
URL: https://github.com/coil-kt/coil
VCS: https://github.com/coil-kt/coil.git

ExcludeArch: %ix86

Source0: %name-%version.tar
Patch0: %name-system.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: kotlinx-atomicfu
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compose-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm) >= 1.11.0
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-datetime-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-io-okio-jvm)
BuildRequires: mvn(org.jetbrains.skiko:skiko-awt)
BuildRequires: skiko
BuildRequires: mvn(org.jetbrains.compose.foundation:foundation-desktop)
BuildRequires: mvn(com.squareup.okio:okio-jvm)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm) >= 3.6.1
BuildRequires: mvn(dev.drewhamilton.poko:poko-gradle-plugin)
BuildRequires: mvn(dev.drewhamilton.poko:poko-compiler-plugin)
BuildRequires: mvn(dev.drewhamilton.poko:poko-annotations-jvm)
BuildRequires: mvn(junit:junit)

%description
Coil loads, caches, and decodes images for Kotlin applications. This
package contains the singleton image loader for desktop JVM applications.

%package core
Summary: Core image-loading API and implementation
Group: Development/Java
Requires: skiko

%description core
Core image-loading API and implementation for Coil.

%package compose
Summary: Compose integration with a singleton image loader
Group: Development/Java

%description compose
Compose integration with a singleton image loader for Coil.

%package compose-core
Summary: Core Compose image-loading components
Group: Development/Java

%description compose-core
Core Compose image-loading components for Coil.

%package network-core
Summary: Core network fetcher and extension API
Group: Development/Java

%description network-core
Core network fetcher and extension API for Coil.

%package network-ktor3
Summary: Ktor 3 network fetcher
Group: Development/Java

%description network-ktor3
Ktor 3 network fetcher for Coil.

%package svg
Summary: SVG decoder backed by Skia
Group: Development/Java

%description svg
SVG decoder backed by Skia for Coil.

%package test
Summary: Public image-loading test helpers
Group: Development/Java

%description test
Public image-loading test helpers for Coil.

%package bom
Summary: Maven dependency management for Coil JVM modules
Group: Development/Java
BuildArch: noarch

%description bom
Maven dependency management for Coil JVM modules.

%prep
%setup -q
%autopatch -p1
# The upstream build includes Android, Kotlin/Native and browser toolchains.
mv buildSrc .upstream-buildSrc
cp alt-gradle/settings.gradle settings.gradle
cp alt-gradle/build.gradle build-alt.gradle

%mvn_package io.coil-kt.coil3:coil %name
%mvn_package io.coil-kt.coil3:coil-jvm %name
%mvn_package io.coil-kt.coil3:coil-core core
%mvn_package io.coil-kt.coil3:coil-core-jvm core
%mvn_package io.coil-kt.coil3:coil-compose compose
%mvn_package io.coil-kt.coil3:coil-compose-jvm compose
%mvn_package io.coil-kt.coil3:coil-compose-core compose-core
%mvn_package io.coil-kt.coil3:coil-compose-core-jvm compose-core
%mvn_package io.coil-kt.coil3:coil-network-core network-core
%mvn_package io.coil-kt.coil3:coil-network-core-jvm network-core
%mvn_package io.coil-kt.coil3:coil-network-ktor3 network-ktor3
%mvn_package io.coil-kt.coil3:coil-network-ktor3-jvm network-ktor3
%mvn_package io.coil-kt.coil3:coil-svg svg
%mvn_package io.coil-kt.coil3:coil-svg-jvm svg
%mvn_package io.coil-kt.coil3:coil-test test
%mvn_package io.coil-kt.coil3:coil-test-jvm test
%mvn_package io.coil-kt.coil3:coil-bom bom
%mvn_package :::sources: __noinstall

%build
%gradle_publish --no-configuration-cache --max-workers=2 -Dorg.gradle.jvmargs=-Xmx3g

%install
# xgradle matches POM filename prefixes. Register each artifact once.
%gradle_register --artifacts=coil- --exclude-artifacts=coil-bom-
%gradle_register_bom --artifacts=coil-bom-
%gradle_install

%check
%gradle_check --no-configuration-cache --max-workers=2 -Dorg.gradle.jvmargs=-Xmx3g
find coil* internal/test-utils -path '*/test-results/jvmTest/TEST-*.xml' \
    -exec grep '^<testsuite ' {} +

%files -f .mfiles-%name
%doc LICENSE.txt

%files core -f .mfiles-core

%files compose -f .mfiles-compose

%files compose-core -f .mfiles-compose-core

%files network-core -f .mfiles-network-core

%files network-ktor3 -f .mfiles-network-ktor3

%files svg -f .mfiles-svg

%files test -f .mfiles-test

%files bom -f .mfiles-bom

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 3.6.3-alt1
- Initial build for ALT.
