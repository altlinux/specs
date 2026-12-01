%define _unpackaged_files_terminate_build 1

Name: kotlin-sdk
Version: 0.16.0
Release: alt1

Summary: Kotlin SDK for the Model Context Protocol
License: MIT
Group: Development/Java
Url: https://github.com/modelcontextprotocol/kotlin-sdk
VCS: https://github.com/modelcontextprotocol/kotlin-sdk.git
BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: rpm-build-java-osgi
BuildRequires: kotlin-gradle-plugin
BuildRequires: kotlinx-atomicfu
BuildRequires: kotlin-stdlib
BuildRequires: kotlin-reflect
BuildRequires: kotlinx-coroutines
BuildRequires: kotlinx-serialization
BuildRequires: kotlinx-io
BuildRequires: kotlinx-collections-immutable
BuildRequires: kotlin-logging
BuildRequires: ktor-client-core
BuildRequires: ktor-server-content-negotiation
BuildRequires: ktor-server-core
BuildRequires: ktor-server-sse
BuildRequires: ktor-server-websockets
BuildRequires: ktor-serialization-kotlinx-json

%description
Kotlin implementation of the Model Context Protocol with client, server,
protocol core, and umbrella JVM modules.

%package core
Summary: Core protocol types for the Model Context Protocol Kotlin SDK
Group: Development/Java

%description core
Core protocol, JSON-RPC, and transport abstractions for the Kotlin SDK.

%package client
Summary: Client library for the Model Context Protocol Kotlin SDK
Group: Development/Java

%description client
Client implementation for the Model Context Protocol Kotlin SDK.

%package server
Summary: Server library for the Model Context Protocol Kotlin SDK
Group: Development/Java

%description server
Server implementation for the Model Context Protocol Kotlin SDK.

%prep
%setup -q
%autopatch -p1

# A 32-bit JVM cannot represent the upstream 4 GiB heap.
if [ "$(getconf LONG_BIT)" = 32 ]; then
    sed -i '/^\(org\.gradle\.jvmargs\|kotlin\.daemon\.jvmargs\)=/s/-Xmx4[gG]/-Xmx1g/' \
        gradle.properties
fi

find . -type f \( -name '*.jar' -o -name '*.class' \) -delete

%build
%gradle_publish -PaltJvmOnly=true -x :kotlin-sdk-testing:publishToMavenLocal

%install
%mvn_package io.modelcontextprotocol:kotlin-sdk-core-jvm core
%mvn_package io.modelcontextprotocol:kotlin-sdk-client-jvm client
%mvn_package io.modelcontextprotocol:kotlin-sdk-server-jvm server
%mvn_package io.modelcontextprotocol:kotlin-sdk-jvm
%gradle_register \
    --artifacts=kotlin-sdk-core-jvm-,kotlin-sdk-client-jvm-,kotlin-sdk-server-jvm-,kotlin-sdk-jvm-
%gradle_install

%files -f .mfiles
%doc LICENSE

%files core -f .mfiles-core

%files client -f .mfiles-client

%files server -f .mfiles-server

%changelog
* Sun Nov 22 2026 Ivan Khanas <xeno@altlinux.org> 0.16.0-alt1
- Initial build for ALT Linux.
