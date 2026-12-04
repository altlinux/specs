%define _unpackaged_files_terminate_build 1

Name: compose-multiplatform
Version: 1.12.2
Release: alt1

Summary: Desktop components for Compose Multiplatform
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/compose-multiplatform
VCS: https://github.com/JetBrains/compose-multiplatform.git

Source0: %name-%version.tar
Patch0: 0001-Build-and-publish-the-Linux-JVM-libraries-offline.patch
Patch1: 0002-Use-the-system-Kotlin-plugin-versions.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: xgradle
BuildRequires: mvn(org.gradle.kotlin:gradle-kotlin-dsl-plugins)
BuildRequires: java-17-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-gradle-plugin)
BuildRequires: mvn(org.jetbrains.compose.runtime:runtime)
BuildRequires: mvn(org.jetbrains.compose.runtime:runtime-desktop)
BuildRequires: mvn(org.jetbrains.compose.foundation:foundation)
BuildRequires: mvn(org.jetbrains.compose.foundation:foundation-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-desktop)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test-jvm)
BuildRequires: mvn(org.jetbrains.skiko:skiko-awt)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
The Compose Multiplatform components supply resource loading, preview
declarations, animated images and split panes for Kotlin desktop applications.
The source also supplies the JVM tools used for Compose desktop previews.

%package resources
Summary: Resource loading for Compose Multiplatform
Group: Development/Java

%description resources
Compose APIs for reading strings, images, fonts and other resources.

%package tooling-preview
Summary: Preview declarations for Compose Multiplatform
Group: Development/Java

%description tooling-preview
The Compose Multiplatform annotation API for previewing composables.

%package animatedimage
Summary: Animated images for Compose Multiplatform
Group: Development/Java

%description animatedimage
The Compose Multiplatform API for displaying animated images.

%package splitpane
Summary: Split panes for Compose Multiplatform
Group: Development/Java

%description splitpane
The Compose Multiplatform API for resizable split panes.

%package preview-rpc
Summary: Remote protocol for Compose desktop previews
Group: Development/Java

%description preview-rpc
The JVM protocol and client for a Compose desktop preview process.

%package jdk-version-probe
Summary: JDK version probe for Compose Multiplatform
Group: Development/Java

%description jdk-version-probe
A JVM tool to determine the Java version for the Compose Gradle plugin.

%prep
%setup
%autopatch -p1

if [ "$(getconf LONG_BIT)" = 32 ]; then
    cat >> components/gradle.properties <<EOF

org.gradle.jvmargs=-Xmx1280m -Dfile.encoding=UTF-8
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
EOF
fi

%build
%gradle_publish -p components -Pdeploy.version=%version

%install
artifacts=components-resources-,components-ui-tooling-preview-
artifacts=$artifacts,components-animatedimage-,components-splitpane-
artifacts=$artifacts,preview-rpc-,gradle-plugin-internal-jdk-version-probe-
%gradle_register --artifacts="$artifacts"
%mvn_package org.jetbrains.compose.components:components-resources* resources
%mvn_package org.jetbrains.compose.components:components-ui-tooling-preview* tooling-preview
%mvn_package org.jetbrains.compose.components:components-animatedimage* animatedimage
%mvn_package org.jetbrains.compose.components:components-splitpane* splitpane
%mvn_package org.jetbrains.compose:preview-rpc preview-rpc
%mvn_package org.jetbrains.compose:gradle-plugin-internal-jdk-version-probe jdk-version-probe
%gradle_install

%check
%gradle_check -p components -Pdeploy.version=%version

%files
%doc LICENSE.txt license/third_party/aosp_license.txt
%doc license/third_party/notosans_OFL.txt

%files resources -f .mfiles-resources

%files tooling-preview -f .mfiles-tooling-preview

%files animatedimage -f .mfiles-animatedimage

%files splitpane -f .mfiles-splitpane

%files preview-rpc -f .mfiles-preview-rpc

%files jdk-version-probe -f .mfiles-jdk-version-probe

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 1.12.2-alt1
- Initial build for ALT.
