%define _unpackaged_files_terminate_build 1
%define upstream_version %{version}-alpha07

Name: compose-swing-ui
Version: 0.1.0
Release: alt0.1

Summary: Compose libraries for Swing applications
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/compose-swing-ui
VCS: https://github.com/JetBrains/compose-swing-ui.git

Source0: %name-%version.tar
Patch0: 0001-Build-and-publish-the-Swing-libraries-offline.patch
Patch1: 0002-Build-with-Kotlin-2.5.patch
Patch2: 0003-Resolve-the-system-Kotlin-test-compiler.patch
Patch3: 0004-Keep-modifier-reconciliation-in-its-package.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: python3
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.gradle.kotlin:gradle-kotlin-dsl-plugins)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-gradle-plugin)
BuildRequires: mvn(androidx.compose.runtime:runtime-desktop)
BuildRequires: mvn(androidx.lifecycle:lifecycle-runtime-compose-desktop)
BuildRequires: mvn(androidx.tracing:tracing-desktop)
BuildRequires: mvn(androidx.annotation:annotation-jvm:1.10.0)
BuildRequires: mvn(androidx.collection:collection-jvm:1.6.0)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-swing)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit5)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compose-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test-jvm)
BuildRequires: mvn(org.jetbrains.compose.runtime:runtime-saveable-desktop)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(io.mockk:mockk-jvm)
BuildRequires: xvfb-run

%description
Build Swing interfaces with the Compose runtime. The library provides
declarative Swing components, modifiers, layouts and animation.

%package foundation
Summary: Layouts for Compose Swing
Group: Development/Java

%description foundation
Layout primitives for Compose Swing interfaces.

%package animation
Summary: Animations for Compose Swing
Group: Development/Java

%description animation
Compose animations for Swing layouts and components.

%package test
Summary: Test harness for Compose Swing
Group: Development/Java

%description test
Test utilities for driving and inspecting Compose Swing interfaces.

%prep
%setup
%autopatch -p1

if [ "$(getconf LONG_BIT)" = 32 ]; then
    cat >> gradle.properties <<EOF

org.gradle.jvmargs=-Xmx1280m -Dfile.encoding=UTF-8
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
EOF
fi

%build
export JAVA_HOME=%_jvmdir/java-21-openjdk
python3 select-maven-metadata.py %_datadir/maven-metadata \
    "$PWD/.alt-maven-metadata" %_datadir/xmvn/configuration.xml "$PWD/.alt-xdg"
%gradle_publish -Pversion="%upstream_version" \
    -Dmaven.metadata.dir="$PWD/.alt-maven-metadata"

%install
%gradle_register --artifacts=swing-ui-
%mvn_package org.jetbrains.compose.swing:swing-ui-foundation foundation
%mvn_package org.jetbrains.compose.swing:swing-ui-animation animation
%mvn_package org.jetbrains.compose.swing:swing-ui-test test
export XDG_CONFIG_HOME="$PWD/.alt-xdg" XDG_CONFIG_DIRS=/var/empty
export XDG_DATA_HOME=/var/empty XDG_DATA_DIRS=/var/empty
%gradle_install

%check
case "$(uname -m)" in
    i?86) echo "Skipping tests on 32-bit x86"; exit 0 ;;
esac
export JAVA_HOME=%_jvmdir/java-21-openjdk
xvfb-run -a %__gradle check %_xgradleflags -Pversion="%upstream_version" \
    -Dmaven.metadata.dir="$PWD/.alt-maven-metadata"

%files -f .mfiles
%doc LICENSE

%files foundation -f .mfiles-foundation

%files animation -f .mfiles-animation

%files test -f .mfiles-test

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 0.1.0-alt0.1
- Initial build for ALT.
