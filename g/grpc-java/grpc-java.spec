%define _unpackaged_files_terminate_build 1

Name: grpc-java
Version: 1.85.1
Release: alt2

Summary: gRPC framework for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/grpc/grpc-java
VCS: https://github.com/grpc/grpc-java.git

Source0: %name-%version.tar
Patch0: 0001-Build-JVM-modules-with-system-dependencies.patch
Patch1: 0002-Call-the-real-readInt-method-in-buffer-tests.patch
Patch2: 0003-Fix-Netty-response-and-TLS-test-expectations.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: gcc-c++
BuildRequires: pkgconfig(protobuf)
BuildRequires: pkgconfig(absl_strings)
BuildRequires: protobuf-compiler
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(com.google.errorprone:error_prone_annotations)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(com.google.android:annotations)
BuildRequires: mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires: mvn(io.perfmark:perfmark-api)
BuildRequires: mvn(io.netty:netty-codec-http2)
BuildRequires: mvn(io.netty:netty-handler-proxy)
BuildRequires: mvn(io.netty:netty-transport-native-unix-common)
BuildRequires: mvn(io.netty:netty-transport-classes-epoll)
BuildRequires: mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.google.protobuf:protobuf-javalite)
BuildRequires: mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(com.google.guava:guava-testlib)
BuildRequires: mvn(com.google.truth:truth)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(io.opencensus:opencensus-api)
BuildRequires: mvn(io.opencensus:opencensus-contrib-grpc-metrics)

%description
gRPC Java provides strongly typed, cross-platform remote procedure calls
with HTTP/2 transports and Protocol Buffers.

%package api
Summary: gRPC Java API library
Group: Development/Java
BuildArch: noarch

%description api
The gRPC Java API, including context propagation, deadlines, metadata,
channel and server interfaces.

%package context
Summary: Context compatibility artifact for gRPC Java
Group: Development/Java
BuildArch: noarch

%description context
The upstream context compatibility artifact. Its context classes are
provided by the gRPC API artifact through its normal Maven dependency.

%package core
Summary: gRPC Java core implementation
Group: Development/Java
BuildArch: noarch

%description core
The client and server implementations shared by the gRPC Java transports.

%package inprocess
Summary: In-process transport for gRPC Java
Group: Development/Java
BuildArch: noarch

%description inprocess
A gRPC Java transport for clients and servers in the same process.

%package netty
Summary: Netty transport for gRPC Java
Group: Development/Java
BuildArch: noarch

%description netty
The gRPC Java HTTP/2 transport using the system Netty libraries.

%package protobuf
Summary: Protocol Buffers integration for gRPC Java
Group: Development/Java
BuildArch: noarch

%description protobuf
Protocol Buffers message and status marshallers for gRPC Java.

%package protobuf-lite
Summary: Protocol Buffers Lite integration for gRPC Java
Group: Development/Java
BuildArch: noarch

%description protobuf-lite
Marshallers for gRPC Java applications using the Protocol Buffers Lite runtime.

%package stub
Summary: RPC stubs for gRPC Java
Group: Development/Java
BuildArch: noarch

%description stub
Client and server stub support used by generated gRPC Java bindings.

%package util
Summary: Utilities for gRPC Java transports
Group: Development/Java
BuildArch: noarch

%description util
Shared resolver, load-balancer and transport utilities for gRPC Java.

%package -n protoc-gen-grpc-java
Summary: gRPC Java code generator for the Protocol Buffers compiler
Group: Development/Other

%description -n protoc-gen-grpc-java
A protoc plug-in that generates the client and server bindings for gRPC Java
services defined in Protocol Buffers schemas.

%prep
%setup
%autopatch -p1
%mvn_file io.grpc:grpc-api %name-api/grpc-api
%mvn_file io.grpc:grpc-context %name-api/grpc-context
%mvn_package io.grpc:grpc-api api
%mvn_package io.grpc:grpc-context context
%mvn_package io.grpc:grpc-core core
%mvn_package io.grpc:grpc-inprocess inprocess
%mvn_package io.grpc:grpc-netty netty
%mvn_package io.grpc:grpc-protobuf protobuf
%mvn_package io.grpc:grpc-protobuf-lite protobuf-lite
%mvn_package io.grpc:grpc-stub stub
%mvn_package io.grpc:grpc-util util

%build
LC_ALL=C.UTF-8 %gradle_publish -p gradle/altlinux \
    -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk
%__cxx %optflags -std=c++17 -DGRPC_VERSION=%version \
    $(pkg-config --cflags protobuf absl_strings) \
    compiler/src/java_plugin/cpp/java_generator.cpp \
    compiler/src/java_plugin/cpp/java_plugin.cpp \
    -o protoc-gen-grpc-java -lprotoc \
    $(pkg-config --libs protobuf absl_strings)

%install
%gradle_register --artifacts=grpc-
%gradle_install
install -Dpm0755 protoc-gen-grpc-java %buildroot%_bindir/protoc-gen-grpc-java

%check
LC_ALL=C.UTF-8 %gradle_check -p gradle/altlinux \
    -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk \
    -x :grpc-testing:test -x :grpc-testing-proto:test -x :grpc-census:test
mkdir -p build/compiler-check
protoc --plugin=protoc-gen-grpc-java="$PWD/protoc-gen-grpc-java" \
    -I testing-proto/src/main/proto --grpc-java_out=build/compiler-check \
    testing-proto/src/main/proto/io/grpc/testing/protobuf/simpleservice.proto
test -s build/compiler-check/io/grpc/testing/protobuf/SimpleServiceGrpc.java

%files api -f .mfiles-api
%doc LICENSE NOTICE.txt

%files context -f .mfiles-context

%files core -f .mfiles-core

%files inprocess -f .mfiles-inprocess

%files netty -f .mfiles-netty

%files protobuf -f .mfiles-protobuf

%files protobuf-lite -f .mfiles-protobuf-lite

%files stub -f .mfiles-stub

%files util -f .mfiles-util

%files -n protoc-gen-grpc-java
%_bindir/protoc-gen-grpc-java
%doc LICENSE NOTICE.txt

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.85.1-alt2
- Build the JVM runtime modules and the protoc plug-in.

* Wed Nov 04 2026 Ivan Khanas <xeno@altlinux.org> 1.85.1-alt1
- Initial build for ALT.
