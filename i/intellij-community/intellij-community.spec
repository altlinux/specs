%define _unpackaged_files_terminate_build 1
%define idea_build 263.8311.190
%define pycharm_build 263.8311.194

%ifarch aarch64
%define idea_arch aarch64
%define skiko_arch arm64
%define webp_archive_arch AArch64
%define fsnotifier_arch aarch64
%define pty4j_arch aarch64
%define archive_arch_suffix -aarch64
%else
%define idea_arch x64
%define skiko_arch x64
%define webp_archive_arch X86_64
%define fsnotifier_arch amd64
%define pty4j_arch x86-64
%define pydev_attach_flags -nostartfiles
%endif

Name: intellij-community
Version: 2026.3.1
Release: alt1

Summary: Shared sources for IntelliJ IDEA Community and PyCharm Community
# LICENSE.txt names Apache-2.0 for both products. Third-party notices accompany the distributions.
License: Apache-2.0
Group: Development/Tools
URL: https://www.jetbrains.com
VCS: https://github.com/JetBrains/intellij-community.git
ExclusiveArch: x86_64 aarch64

# Gear exports of the pinned upstream IDEA and Android source trees.
Source0: %name-%version.tar
Source1: intellij-android.tar

# Pinned Bazel registry and offline distribution archives verified in Source22.
Source2: bazel-central-registry.tar.gz
Source3: bazel-hermetic-launcher.tar.gz
Source4: bazel-rules-rs.tar.gz
Source5: bazel-rules-nodejs.tar.gz
Source6: bazel-rules-rust.tar.gz

# ALT build helpers and the Maven input manifest.
Source7: alt-bazel
Source8: prepare-bazel-inputs.py
Source9: install-system-jars.py
Source10: prepare-kotlin-toolchains.py
Source11: stage-git-maven.py
Source12: git-maven-inputs.tsv
Source13: rebuild-rngom
Source14: install-system-jar-modules.py

# Gear export of the pinned upstream SQLite JNI sources.
Source15: sqliteij-jni.tar

# Patches for the system Bazel rules and Protobuf tools.
Source16: rules-jvm-external-system-jars.patch
Source17: protobuf-system-tools.patch

# Installer inputs, locked Rust sources and third-party notices.
Source18: stage-installer-maven.py
Source19: intellij-native-crates.tar.gz
Source20: build-native-installers
Source21: intellij-native-notices.tar.gz
Source22: archive-lock.tsv
Source23: com.jetbrains.intellij.idea.community.metainfo.xml
Source24: com.jetbrains.pycharm.community.metainfo.xml

# Offline Bazel, host toolchains and installer inputs
Patch1: 0001-Resolve-external-Maven-files-through-the-system-XMvn.patch
Patch2: 0002-Load-kt_compiler_plugin-from-rules_kotlin-core.patch
Patch3: 0003-Translate-options-to-the-installed-rules-kotlin-API.patch
Patch4: 0004-Match-ALT-capabilities-for-classified-Maven-artifacts.patch
Patch5: 0005-Register-the-IDE-Build-Tools-API-classpath.patch
Patch6: 0006-Omit-test-outputs-from-Community-installer-runs.patch
Patch7: 0007-Keep-optional-source-attachments-out-of-binary-imports.patch
Patch8: 0008-Use-the-host-C-C-toolchain-for-Linux.patch
Patch9: 0009-Build-Linux-archives-without-a-bundled-JBR.patch
Patch10: 0010-Record-Maven-artifact-RPM-owner-and-content-digest.patch
Patch11: 0011-Keep-the-original-Maven-filename-in-provenance.patch
Patch12: 0012-Keep-foreign-Rust-toolchains-out-of-Linux-analysis.patch
Patch13: 0013-Derive-installer-JARs-from-production-JPS-libraries.patch
Patch14: 0014-Resolve-the-verified-fastutil-8.5.18-jb1-boundary.patch
Patch15: 0015-Honor-distribution-flags-for-the-Linux-file-watcher.patch
Patch16: 0016-Omit-the-optional-JetBrains-Backup-and-Sync-plugin.patch
Patch17: 0017-Expose-system-Java-tools-under-Linux-execution-labels.patch

# System libraries and Community build dependencies
Patch18: 0018-Use-system-CatBoost-for-MLAPI.patch
Patch19: 0019-Resolve-the-versioned-Grazie-NLP-common.patch
Patch20: 0020-Resolve-Compose-desktop-saveable-from-the-system-RPM.patch
Patch21: 0021-Verify-XMvn-versioned-compatibility-capabilities.patch
Patch23: 0023-Use-system-savedstate-compose-for-desktop.patch
Patch24: 0024-Use-the-system-fastutil-for-the-8.5.15-desktop-API.patch
Patch25: 0025-Exclude-two-TEST-only-library-wrappers-from-installers.patch
Patch26: 0026-Exclude-TEST-only-MockK-JVM-from-installers.patch
Patch27: 0027-Exclude-Fleet-S3-publishing-from-Community-installers.patch
Patch28: 0028-Build-Cucumber-5-formatter-with-the-provided-event-API.patch
Patch29: 0029-Select-the-JLine-4-XMvn-compatibility-artifacts.patch
Patch30: 0030-Omit-Dokka-from-Community-RPM-builds.patch
Patch31: 0031-Port-the-dedicated-Maven-indexer-to-Indexer-7.patch
Patch32: 0032-Omit-unused-test-library-wrappers-from-installers.patch
Patch33: 0033-Select-system-Kryo-5-for-Community.patch
Patch34: 0034-Use-system-jars-for-the-dedicated-indexer-classpath.patch
Patch35: 0035-Exclude-the-HTML-reporter-from-Cucumber-formatters.patch
Patch36: 0036-Select-Community-installer-Linux-native-inputs.patch
Patch37: 0037-Select-Linux-FFmpeg-and-JavaCPP-host-libraries.patch
Patch38: 0038-Use-the-IntelliJ-coroutines-fork-in-the-Kotlin-worker.patch
Patch39: 0039-Keep-the-Cucumber-formatter-provided-classpaths-on-the-event-APIs.patch
Patch40: 0040-Resolve-JetBrains-Maven-unique-snapshots.patch
Patch41: 0041-Build-Fleet-with-the-Community-ZIP-modules.patch
Patch42: 0042-Check-the-newer-Lifecycle-desktop-API.patch
Patch43: 0043-Use-system-fastutil-in-the-Bazel-worker.patch
Patch44: 0044-Run-Kotlin-JarJar-with-system-JarJar-and-ASM.patch

# Product profiles and IDE integrations
Patch45: 0045-Keep-optional-Android-render-modules-out-of-the-Community-installers.patch
Patch46: 0046-Keep-the-Android-Studio-SDK-document-store-out-of-Community.patch
Patch47: 0047-Use-system-JGoodies-Forms-in-designer-and-compiler.patch
Patch48: 0048-Decode-first-component-Forms-specifications.patch
Patch49: 0049-Compile-the-optional-trainer-with-the-Tips-API.patch
Patch50: 0050-Derive-product-specific-Community-installer-inputs.patch
Patch51: 0051-Select-matching-Linux-Netty-JNI-inputs.patch
Patch52: 0052-Use-the-system-JCEF-native-bundle-in-Linux-RPM-layouts.patch
Patch53: 0053-Use-system-XML-RPC-for-Bugzilla-and-Trac.patch
Patch54: 0054-Use-current-Maven-Archetype-in-the-Maven-3-server.patch
Patch55: 0055-Keep-the-RPM-CPU-across-the-JVM-transition.patch
Patch56: 0056-Drop-the-duplicate-Archetype-2-catalog.patch
Patch57: 0057-Decode-XML-RPC-service-faults-over-HTTP.patch
Patch58: 0058-Keep-system-Ant-components-used-by-the-bundled-Gradle-integration.patch
Patch59: 0059-Resolve-Maven-4-and-Resolver-2-with-versioned-RPMs.patch
Patch60: 0060-Build-the-JPS-model-converter-against-Community-sources.patch
Patch61: 0061-Use-the-system-javax-APIs-required-by-Mantis-SOAP.patch
Patch62: 0062-Select-SLF4J-2-for-the-Maven-4-server.patch
Patch63: 0063-Use-system-NavigationEvent-Compose-for-the-Desktop-profile.patch
Patch64: 0064-Use-the-complete-pinned-worker-Maven-lock.patch

# System runtime libraries, JNI and Bazel worker inputs
Patch65: 0065-Use-system-Jing-and-Trang.patch
Patch66: 0066-Keep-the-XML-schemas-in-one-content-module.patch
Patch67: 0067-Read-system-JARs-from-content-module-manifests.patch
Patch68: 0068-Use-the-system-WebP-JNI.patch
Patch69: 0069-Keep-Compose-Swing-tests-in-the-test-target.patch
Patch70: 0070-Resolve-javax-activation-requests-with-the-javax-API.patch
Patch71: 0071-Match-the-release-SQLite-executeBatch-JNI-void-signature.patch
Patch72: 0072-Load-the-source-built-SQLite-JNI-bridge-from-the-VCS-plugin-native-directory.patch
Patch73: 0073-Select-the-Maven-4-settings-security-dispatcher.patch
Patch74: 0074-Resolve-the-Cucumber-shaded-dependency.patch
Patch75: 0075-Select-system-AndroidX-and-JAXB-providers.patch
Patch76: 0076-Resolve-Skiko-with-the-Linux-runtime-for-the-build-CPU.patch
Patch77: 0077-Use-Apache-Maven-Wrapper-in-the-Maven-test-framework.patch
Patch78: 0078-Use-Maven-Resolver-and-the-dedicated-Maven-indexer.patch
Patch79: 0079-Use-the-JVM-FUS-reporting-API-for-Bazel-consumers.patch
Patch80: 0080-Use-the-system-gRPC-Netty-transport.patch
Patch82: 0082-Resolve-the-Netty-modules-without-the-empty-aggregate-JAR.patch
Patch83: 0083-Keep-Test-Discovery-Plugin-Base-in-the-test-runtime.patch
Patch84: 0084-Drop-the-unused-Patronus-library-from-Community-code-ownership.patch
Patch85: 0085-Keep-Studio-Platform-out-of-the-Community-Gradle-DSL-installer.patch
Patch86: 0086-Resolve-Community-JGit-through-the-system-Maven-modules.patch
Patch87: 0087-Resolve-the-bundled-Groovy-modules-from-Apache-Groovy.patch
Patch88: 0088-Align-the-installer-library-model-with-the-FUS-and-Netty-artifacts.patch
Patch89: 0089-Select-the-RPM-metadata-for-AndroidX-Collection-and-JSON-java.patch
Patch90: 0090-Use-packaged-Bazel-worker-and-shared-Android-rules.patch

# JPS and Kotlin worker compatibility
Patch92: 0092-Resolve-TeamCity-artifacts-and-use-binary-JPS-classpaths.patch
Patch93: 0093-Compile-the-external-JPS-javac-process-with-the-split-Netty-codecs.patch
Patch94: 0094-Qualify-JPS-difference-method-references-with-the-declaring-interface.patch
Patch95: 0095-Reference-Object-when-comparing-incremental-snapshot-elements.patch
Patch96: 0096-Include-the-OpenTelemetry-context-runtime-dependency-in-the-JVM-worker.patch
Patch97: 0097-Include-the-JCTools-runtime-of-OpenTelemetry-trace.patch
Patch98: 0098-Translate-Kotlin-options-for-the-IDE-compiler-worker.patch
Patch100: 0100-Delete-Aether-tracking-files-under-the-same-per-file-mutex.patch
Patch101: 0101-Select-the-SLF4J-2-JUL-provider-for-Maven-Aether.patch
Patch102: 0102-Build-the-platform-CGLIB-enhancer-against-unshaded-ASM.patch
Patch103: 0103-Run-Fleet-KSP-with-the-system-analysis-implementation-and-runtime.patch
Patch104: 0104-Keep-the-Maven-server-indexer-compatible-with-Java-8-source.patch
Patch105: 0105-Query-project-root-storage-with-its-entity-class.patch
Patch106: 0106-Resolve-the-JUnit-6-plugin-libraries-through-co-installed-RPMs.patch
Patch107: 0107-Resolve-JAXB-with-standard-XMvn-metadata.patch
Patch108: 0108-Authenticate-both-ends-of-the-Gradle-tooling-proxy.patch
Patch109: 0109-Keep-the-Fleet-worker-tracing-API-ahead-of-the-Kotlin-compiler.patch

# Maven, UI and language tooling APIs
Patch110: 0110-Adapt-Maven-3-server-model-conversion.patch
Patch111: 0111-Use-SPDX-2-model-and-store-APIs.patch
Patch112: 0112-Use-the-runtime-document-namespace-for-SPDX-references.patch
Patch113: 0113-Parse-Kotlin-Gradle-plugin-versions-with-tooling-core.patch
Patch114: 0114-Stage-SPDX-model-jars-in-the-installer-project-model.patch
Patch115: 0115-Use-the-Plexus-managed-Maven-model-validator.patch
Patch118: 0118-Use-nullable-Python-lookup-inputs-with-system-StreamEx.patch
Patch119: 0119-Configure-signing-for-the-local-settings-sync-repository.patch
Patch120: 0120-Adapt-the-JSON-Schema-wrapper-to-networknt-3.patch
Patch121: 0121-Use-the-filtered-Python-expression-with-StreamEx.patch

# Kotlin, Grazie and Python API compatibility
Patch122: 0122-Keep-JVM-incremental-compilation-on-Kotlin-2.5.patch
Patch123: 0123-Keep-Kotlin-2.4-progressive-checks.patch
Patch124: 0124-Read-active-Kotlin-options-in-the-JPS-converter.patch
Patch125: 0125-Remove-the-retired-Gradle-KPM-import.patch
Patch126: 0126-Use-Kotlin-2.5-compiler-argument-helpers.patch
Patch129: 0129-Drop-the-obsolete-Trang-URL-exception-catch.patch
Patch130: 0130-Resolve-split-Grazie-rules-through-XMvn.patch
Patch131: 0131-Match-Kotlin-2.5-Extras-serialization-nullability.patch
Patch132: 0132-Declare-PyCharm-installer-and-Hatch-deps.patch
Patch133: 0133-Keep-SAX-failures-in-the-RELAX-NG-validation-handler.patch
Patch134: 0134-Adapt-the-Python-console-transport-to-Thrift-0.25.patch
Patch136: 0136-Resize-only-short-Python-package-popup.patch

# Offline packaging, native runtime and distribution metadata
Patch137: 0137-Report-usable-space-without-chroot-mountinfo.patch
Patch138: 0138-Compare-filesystems-when-copying-paths.patch
Patch139: 0139-Skip-discovering-non-bundled-plugins-when-excluded.patch
Patch140: 0140-Use-system-Maven-for-installer-build.patch
Patch141: 0141-Use-an-available-system-Ghostty-VT-library.patch
Patch142: 0142-Stage-the-Kotlin-distribution-for-IDEA.patch
Patch143: 0143-Use-the-system-JBR-for-Linux-build-time-IDE-startup.patch
Patch144: 0144-Add-FastDoubleParser-to-Jackson-3.patch
Patch145: 0145-Use-Jakarta-JAXB-in-the-shared-IDE-module.patch
Patch146: 0146-Build-plugin-assets-only-for-selected-platforms.patch
Patch147: 0147-Record-ALT-third-party-library-licenses.patch
Patch148: 0148-Normalize-metadata-without-following-symlinks.patch
Patch149: 0149-Stage-system-JNA-native-library-on-Linux.patch
Patch150: 0150-Record-resolved-RPM-JAR-provenance-in-SPDX.patch
Patch151: 0151-Share-MLAPI-Core-across-the-PyCharm-feature-bridges.patch
Patch152: 0152-Resolve-versioned-AndroidX-artifacts.patch
Patch153: 0153-Read-plugin-module-sets-from-the-option-list.patch
Patch154: 0154-Handle-empty-rows-in-the-interpreter-selector.patch
Patch155: 0155-Use-the-Resolver-2-API-in-the-Maven-integration.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: bazel
BuildRequires: bazel-worker-java
BuildRequires: xmvn-tools
BuildRequires: maven
BuildRequires: maven-dependency-plugin
BuildRequires: unzip
BuildRequires: jbr-build-jdk
BuildRequires: fontconfig
BuildRequires: fonts-ttf-dejavu
BuildRequires: libghostty
BuildRequires: libwebp-java
BuildRequires: libsqlite3-devel
BuildRequires: jbr-runtime
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: rustc
BuildRequires: rust-cargo
BuildRequires: protobuf-bazel
BuildRequires: bazel-platforms
BuildRequires: bazel-features
BuildRequires: bazel-skylib
BuildRequires: bazel-rules-cc
BuildRequires: bazel-rules-java
BuildRequires: bazel-java-tools-repository
BuildRequires: bazel-rules-jvm-external
BuildRequires: bazel-rules-kotlin
BuildRequires: bazel-rules-pkg
BuildRequires: bazel-rules-python
BuildRequires: bazel-rules-go
BuildRequires: bazel-gazelle
BuildRequires: bazel-rules-rust-source
BuildRequires: bazel-rules-android
BuildRequires: bazel-apple-support
BuildRequires: bazel-rules-swift
BuildRequires: bazel-rules-shell
BuildRequires: bazel-lib
BuildRequires: bazel-xml-bzl
BuildRequires: bazel-jq-bzl
BuildRequires: bazel-tar-bzl
BuildRequires: bazel-toml
BuildRequires: bazel-with-cfg
BuildRequires: bazel-buildifier-prebuilt
BuildRequires: bazel-hermetic-llvm
BuildRequires: bazel-package-metadata
BuildRequires: bazel-rules-license
BuildRequires: bazel-rules-kotlin-workers

# Maven inputs of the two Linux Community distributions and their build tools.
BuildRequires: mvn(ai.catboost:catboost-common)
BuildRequires: mvn(ai.catboost:catboost-prediction)
BuildRequires: mvn(ai.grazie.api:api-gateway-api-jvm)
BuildRequires: mvn(ai.grazie.api:api-gateway-client-jvm)
BuildRequires: mvn(ai.grazie.auth.product:auth-product-model-jvm)
BuildRequires: mvn(ai.grazie.auth:auth-model-jvm)
BuildRequires: mvn(ai.grazie.auth:gec-agg-model-public-jvm)
BuildRequires: mvn(ai.grazie.client:client-attribute-jvm)
BuildRequires: mvn(ai.grazie.client:client-common-jvm)
BuildRequires: mvn(ai.grazie.client:client-ktor-jvm)
BuildRequires: mvn(ai.grazie.gec:gec-util)
BuildRequires: mvn(ai.grazie.indexing:indexing-provider-api-jvm)
BuildRequires: mvn(ai.grazie.indexing:indexing-server-api-jvm)
BuildRequires: mvn(ai.grazie.llm:llm-agg-api-model-jvm)
BuildRequires: mvn(ai.grazie.model:model-auth-jvm)
BuildRequires: mvn(ai.grazie.model:model-cloud-jvm)
BuildRequires: mvn(ai.grazie.model:model-common-jvm)
BuildRequires: mvn(ai.grazie.model:model-emb-jvm)
BuildRequires: mvn(ai.grazie.model:model-feedback-jvm)
BuildRequires: mvn(ai.grazie.model:model-gateway-jvm)
BuildRequires: mvn(ai.grazie.model:model-gec-jvm)
BuildRequires: mvn(ai.grazie.model:model-indexing-jvm)
BuildRequires: mvn(ai.grazie.model:model-jet-jvm)
BuildRequires: mvn(ai.grazie.model:model-license-jvm)
BuildRequires: mvn(ai.grazie.model:model-llm-jvm)
BuildRequires: mvn(ai.grazie.model:model-ner-jvm)
BuildRequires: mvn(ai.grazie.model:model-nlc-jvm)
BuildRequires: mvn(ai.grazie.model:model-nlp-jvm)
BuildRequires: mvn(ai.grazie.model:model-nmt-jvm)
BuildRequires: mvn(ai.grazie.model:model-qa-jvm)
BuildRequires: mvn(ai.grazie.model:model-quota-jvm)
BuildRequires: mvn(ai.grazie.model:model-task-jvm)
BuildRequires: mvn(ai.grazie.model:model-text-jvm)
BuildRequires: mvn(ai.grazie.model:swagger-annotations-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-common-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-common-jvm:0.9.12)
BuildRequires: mvn(ai.grazie.nlp:nlp-detect-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-langs-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-patterns-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-phonetics-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-similarity-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-tokenizer-jvm)
BuildRequires: mvn(ai.grazie.spell:gec-spell-engine-local)
BuildRequires: mvn(ai.grazie.spell:hunspell-en)
BuildRequires: mvn(ai.grazie.tasks-library:tasks-library-api-jvm)
BuildRequires: mvn(ai.grazie.tasks-library:tasks-library-model-jvm)
BuildRequires: mvn(ai.grazie.tasks.provider.model:tasks-provider-jet-completion-model-jvm)
BuildRequires: mvn(ai.grazie.tasks.provider.model:tasks-provider-proxy-model-jvm)
BuildRequires: mvn(ai.grazie.tasks.provider:tasks-provider-task-schema)
BuildRequires: mvn(ai.grazie.user.cfg:user-cfg-model-jvm)
BuildRequires: mvn(ai.grazie.user.strg:user-strg-model-jvm)
BuildRequires: mvn(ai.grazie.utils:utils-common-jvm)
BuildRequires: mvn(ai.grazie.utils:utils-jwt-jvm)
BuildRequires: mvn(ai.grazie.utils:utils-ktor-jvm)
BuildRequires: mvn(ai.grazie.utils:utils-multiplatform-jvm)
BuildRequires: mvn(ai.grazie:grazie-rule-engine)
BuildRequires: mvn(ai.grazie:grazie-rules-core)
BuildRequires: mvn(ai.grazie:grazie-rules-de)
BuildRequires: mvn(ai.grazie:grazie-rules-en)
BuildRequires: mvn(ai.grazie:grazie-rules-ru)
BuildRequires: mvn(ai.grazie:grazie-rules-uk)
BuildRequires: mvn(ai.grazie:grazie-rules-llm)
BuildRequires: mvn(androidx.annotation:annotation)
BuildRequires: mvn(androidx.annotation:annotation-jvm:1.10.0)
BuildRequires: mvn(androidx.arch.core:core-common)
BuildRequires: mvn(androidx.collection:collection)
BuildRequires: mvn(androidx.collection:collection-jvm:1.6.0)
BuildRequires: mvn(androidx.compose.runtime:runtime-annotation-jvm)
BuildRequires: mvn(androidx.compose.runtime:runtime-desktop)
BuildRequires: mvn(androidx.compose.runtime:runtime-retain-desktop)
BuildRequires: mvn(androidx.graphics:graphics-shapes-desktop)
BuildRequires: mvn(androidx.lifecycle:lifecycle-runtime-compose-desktop)
BuildRequires: mvn(androidx.lifecycle:lifecycle-viewmodel-compose-desktop)
BuildRequires: mvn(androidx.lifecycle:lifecycle-viewmodel-desktop)
BuildRequires: mvn(androidx.lifecycle:lifecycle-viewmodel-savedstate-desktop)
BuildRequires: mvn(androidx.navigationevent:navigationevent-desktop)
BuildRequires: mvn(androidx.savedstate:savedstate-desktop)
BuildRequires: mvn(androidx.tracing:tracing-desktop)
BuildRequires: mvn(aopalliance:aopalliance)
BuildRequires: mvn(at.yawk.lz4:lz4-java)
BuildRequires: mvn(axis:axis)
BuildRequires: mvn(cglib:cglib)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(ch.qos.logback:logback-core)
BuildRequires: mvn(cloud.jetbrains.sdk.ml:jbai-ner-api)
BuildRequires: mvn(cloud.jetbrains.sdk.ml:jbai-tree-api)
BuildRequires: mvn(com.amazon.ion:ion-java)
BuildRequires: mvn(com.amazonaws:aws-java-sdk-core)
BuildRequires: mvn(com.amazonaws:aws-java-sdk-kms)
BuildRequires: mvn(com.amazonaws:aws-java-sdk-s3)
BuildRequires: mvn(com.amazonaws:jmespath-java)
BuildRequires: mvn(com.auth0:java-jwt)
BuildRequires: mvn(com.beust:jcommander)
BuildRequires: mvn(com.carrotsearch:hppc)
BuildRequires: mvn(com.charleskorn.kaml:kaml-jvm)
BuildRequires: mvn(com.dynatrace.hash4j:hash4j)
BuildRequires: mvn(com.eed3si9n.jarjar:jarjar)
BuildRequires: mvn(com.electronwill.night-config:core)
BuildRequires: mvn(com.electronwill.night-config:toml)
BuildRequires: mvn(com.esotericsoftware.kryo:kryo5)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-toml)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-xml)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-joda)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires: mvn(com.fasterxml.jackson.jr:jackson-jr-objects)
BuildRequires: mvn(com.fasterxml.jackson.module:jackson-module-kotlin)
BuildRequires: mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires: mvn(com.fasterxml:aalto-xml)
BuildRequires: mvn(com.github.ajalt.clikt:clikt-core-jvm)
BuildRequires: mvn(com.github.ajalt.clikt:clikt-jvm)
BuildRequires: mvn(com.github.ajalt.colormath:colormath-jvm)
BuildRequires: mvn(com.github.ajalt.mordant:mordant-core-jvm)
BuildRequires: mvn(com.github.ajalt.mordant:mordant-jvm)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(com.github.hypfvieh:dbus-java-core)
BuildRequires: mvn(com.github.hypfvieh:dbus-java-transport-native-unixsocket)
BuildRequires: mvn(com.github.luben:zstd-jni)
BuildRequires: mvn(com.github.marschall:memoryfilesystem)
BuildRequires: mvn(com.github.oshi:oshi-common)
BuildRequires: mvn(com.github.oshi:oshi-core-ffm)
BuildRequires: mvn(com.github.spullara.cli-parser:cli-parser)
BuildRequires: mvn(com.github.weisj:jsvg)
BuildRequires: mvn(com.google.android:annotations)
BuildRequires: mvn(com.google.api.grpc:proto-google-common-protos)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(com.google.devtools.ksp:symbol-processing-aa)
BuildRequires: mvn(com.google.devtools.ksp:symbol-processing-aa-embeddable)
BuildRequires: mvn(com.google.devtools.ksp:symbol-processing-api)
BuildRequires: mvn(com.google.devtools.ksp:symbol-processing-common-deps)
BuildRequires: mvn(com.google.errorprone:error_prone_annotations)
BuildRequires: mvn(com.google.guava:failureaccess)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.inject:guice)
BuildRequires: mvn(com.google.inject:guice::no_aop:)
BuildRequires: mvn(com.google.j2objc:j2objc-annotations)
BuildRequires: protobuf-compiler
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.google.protobuf:protobuf-java-util)
BuildRequires: mvn(com.google.protobuf:protobuf-kotlin)
BuildRequires: mvn(com.googlecode.javaewah:JavaEWAH)
BuildRequires: mvn(com.googlecode.plist:dd-plist)
BuildRequires: mvn(com.h2database:h2-mvstore)
BuildRequires: mvn(com.hankcs:aho-corasick-double-array-trie)
BuildRequires: mvn(com.hierynomus:asn-one)
BuildRequires: mvn(com.jayway.jsonpath:json-path)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.connector-factory)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.core)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.pageant)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.sshagent)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.usocket-jna)
BuildRequires: mvn(com.jcraft:jsch.agentproxy.usocket-nc)
BuildRequires: mvn(com.jcraft:jzlib)
BuildRequires: mvn(com.jetbrains.format-ripper:format-ripper)
BuildRequires: mvn(com.jetbrains.fus.reporting:ap-validation-all)
BuildRequires: mvn(com.jetbrains.fus.reporting:fus-api-jvm)
BuildRequires: mvn(com.jetbrains.infra:download-pgp-verifier)
BuildRequires: mvn(com.jetbrains.ml.models:python-imports-ranking-model)
BuildRequires: mvn(com.jetbrains.mlapi:mlapi-catboost)
BuildRequires: mvn(com.jetbrains.mlapi:mlapi-core)
BuildRequires: mvn(com.jetbrains.rd:rd-core)
BuildRequires: mvn(com.jetbrains.rd:rd-framework)
BuildRequires: mvn(com.jetbrains.rd:rd-gen)
BuildRequires: mvn(com.jetbrains.rd:rd-swing)
BuildRequires: mvn(com.jetbrains.rd:rd-text)
BuildRequires: mvn(com.jgoodies:jgoodies-common)
BuildRequires: mvn(com.jgoodies:jgoodies-forms)
BuildRequires: mvn(com.miglayout:miglayout-core)
BuildRequires: mvn(com.miglayout:miglayout-swing)
BuildRequires: mvn(com.networknt:json-schema-validator)
BuildRequires: mvn(com.opencsv:opencsv)
BuildRequires: mvn(com.squareup.okio:okio-jvm)
BuildRequires: mvn(com.sun.activation:jakarta.activation:1.2.2)
BuildRequires: mvn(com.sun.istack:istack-commons-runtime)
BuildRequires: mvn(com.thoughtworks.qdox:qdox)
BuildRequires: mvn(com.thoughtworks.xstream:xstream)
BuildRequires: mvn(com.typesafe:config)
BuildRequires: mvn(com.vdurmont:emoji-java)
BuildRequires: mvn(commons-beanutils:commons-beanutils)
BuildRequires: mvn(commons-cli:commons-cli)
BuildRequires: mvn(commons-codec:commons-codec)
BuildRequires: mvn(commons-discovery:commons-discovery)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(completion.ml.python.features:ml-completion-prev-exprs-models)
BuildRequires: mvn(dk.brics:automaton)
BuildRequires: mvn(edu.washington.cs.knowitall:openregex)
BuildRequires: mvn(eu.maveniverse.maven.domtrip:domtrip-core)
BuildRequires: mvn(eu.maveniverse.maven.domtrip:domtrip-maven)
BuildRequires: mvn(io.cucumber:cucumber-jvm-deps)
BuildRequires: mvn(io.coil-kt.coil3:coil-compose-core-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-compose-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-core-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-network-core-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-network-ktor3-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-svg-jvm)
BuildRequires: mvn(io.coil-kt.coil3:coil-test-jvm)
BuildRequires: mvn(io.consensys.tuweni:tuweni-toml)
BuildRequires: mvn(io.github.classgraph:classgraph)
BuildRequires: mvn(io.github.oshai:kotlin-logging-jvm)
BuildRequires: mvn(io.github.smiley4:schema-kenerator-core)
BuildRequires: mvn(io.github.smiley4:schema-kenerator-jsonschema)
BuildRequires: mvn(io.github.smiley4:schema-kenerator-serialization)
BuildRequires: mvn(io.github.x-stream:mxparser)
BuildRequires: mvn(io.github.z4kn4fein:semver-jvm)
BuildRequires: mvn(io.grpc:grpc-api)
BuildRequires: mvn(io.grpc:grpc-context)
BuildRequires: mvn(io.grpc:grpc-core)
BuildRequires: mvn(io.grpc:grpc-kotlin-stub)
BuildRequires: mvn(io.grpc:grpc-netty)
BuildRequires: mvn(io.grpc:grpc-protobuf)
BuildRequires: mvn(io.grpc:grpc-protobuf-lite)
BuildRequires: mvn(io.grpc:grpc-stub)
BuildRequires: mvn(io.grpc:grpc-util)
BuildRequires: mvn(io.ktor:ktor-client-auth-jvm)
BuildRequires: mvn(io.ktor:ktor-client-cio-jvm)
BuildRequires: mvn(io.ktor:ktor-client-content-negotiation-jvm)
BuildRequires: mvn(io.ktor:ktor-client-core-jvm)
BuildRequires: mvn(io.ktor:ktor-client-encoding-jvm)
BuildRequires: mvn(io.ktor:ktor-client-java-jvm)
BuildRequires: mvn(io.ktor:ktor-client-logging-jvm)
BuildRequires: mvn(io.ktor:ktor-events-jvm)
BuildRequires: mvn(io.ktor:ktor-http-cio-jvm)
BuildRequires: mvn(io.ktor:ktor-http-jvm)
BuildRequires: mvn(io.ktor:ktor-io-jvm)
BuildRequires: mvn(io.ktor:ktor-network-jvm)
BuildRequires: mvn(io.ktor:ktor-network-tls-jvm)
BuildRequires: mvn(io.ktor:ktor-openapi-schema-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-kotlinx-json-jvm)
BuildRequires: mvn(io.ktor:ktor-serialization-kotlinx-jvm)
BuildRequires: mvn(io.ktor:ktor-server-cio-jvm)
BuildRequires: mvn(io.ktor:ktor-server-content-negotiation-jvm)
BuildRequires: mvn(io.ktor:ktor-server-core-jvm)
BuildRequires: mvn(io.ktor:ktor-server-routing-openapi-jvm)
BuildRequires: mvn(io.ktor:ktor-server-sse-jvm)
BuildRequires: mvn(io.ktor:ktor-sse-jvm)
BuildRequires: mvn(io.ktor:ktor-utils-jvm)
BuildRequires: mvn(io.ktor:ktor-websocket-serialization-jvm)
BuildRequires: mvn(io.ktor:ktor-websockets-jvm)
BuildRequires: mvn(io.modelcontextprotocol:kotlin-sdk-client-jvm)
BuildRequires: mvn(io.modelcontextprotocol:kotlin-sdk-core-jvm)
BuildRequires: mvn(io.modelcontextprotocol:kotlin-sdk-jvm)
BuildRequires: mvn(io.modelcontextprotocol:kotlin-sdk-server-jvm)
BuildRequires: mvn(io.netty:netty-buffer)
BuildRequires: mvn(io.netty:netty-codec)
BuildRequires: mvn(io.netty:netty-codec-base)
BuildRequires: mvn(io.netty:netty-codec-classes-quic)
BuildRequires: mvn(io.netty:netty-codec-compression)
BuildRequires: mvn(io.netty:netty-codec-http)
BuildRequires: mvn(io.netty:netty-codec-http2)
BuildRequires: mvn(io.netty:netty-codec-protobuf)
BuildRequires: mvn(io.netty:netty-codec-socks)
BuildRequires: mvn(io.netty:netty-common)
BuildRequires: mvn(io.netty:netty-handler)
BuildRequires: mvn(io.netty:netty-handler-proxy)
BuildRequires: mvn(io.netty:netty-handler-ssl-ocsp)
BuildRequires: mvn(io.netty:netty-resolver)
BuildRequires: mvn(io.netty:netty-tcnative-boringssl-static)
BuildRequires: mvn(io.netty:netty-tcnative-classes)
BuildRequires: mvn(io.netty:netty-transport)
BuildRequires: mvn(io.netty:netty-transport-classes-epoll)
BuildRequires: mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires: mvn(io.netty:netty-transport-native-unix-common)
BuildRequires: mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires: mvn(io.opentelemetry:opentelemetry-api)
BuildRequires: mvn(io.opentelemetry:opentelemetry-common)
BuildRequires: mvn(io.opentelemetry:opentelemetry-context)
BuildRequires: mvn(io.opentelemetry:opentelemetry-exporter-common)
BuildRequires: mvn(io.opentelemetry:opentelemetry-exporter-logging-otlp)
BuildRequires: mvn(io.opentelemetry:opentelemetry-exporter-otlp)
BuildRequires: mvn(io.opentelemetry:opentelemetry-exporter-otlp-common)
BuildRequires: mvn(io.opentelemetry:opentelemetry-exporter-sender-jdk)
BuildRequires: mvn(io.opentelemetry:opentelemetry-extension-kotlin)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk-common)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk-logs)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk-metrics)
BuildRequires: mvn(io.opentelemetry:opentelemetry-sdk-trace)
BuildRequires: mvn(io.perfmark:perfmark-api)
BuildRequires: mvn(io.vavr:vavr)
BuildRequires: mvn(io.vavr:vavr-match)
BuildRequires: mvn(isorelax:isorelax)
BuildRequires: mvn(it.krzeminski:snakeyaml-engine-kmp-jvm)
BuildRequires: mvn(it.unimi.dsi:fastutil)
BuildRequires: mvn(jakarta.activation:jakarta.activation-api)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(jakarta.xml.soap:jakarta.xml.soap-api:1.4.2)
BuildRequires: mvn(javax.annotation:javax.annotation-api)
BuildRequires: mvn(javax.annotation:jsr250-api)
BuildRequires: mvn(javax.enterprise:cdi-api)
BuildRequires: mvn(javax.inject:javax.inject)
BuildRequires: mvn(javax.measure:unit-api)
BuildRequires: mvn(jaxen:jaxen)
BuildRequires: mvn(joda-time:joda-time)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.fellbaum:jemoji)
BuildRequires: mvn(net.i2p.crypto:eddsa)
BuildRequires: mvn(net.java.dev.jna:jna)
BuildRequires: mvn(net.java.dev.jna:jna-platform)
BuildRequires: mvn(net.jcip:jcip-annotations)
BuildRequires: mvn(net.loomchild:segment)
BuildRequires: mvn(net.minidev:accessors-smart)
BuildRequires: mvn(net.minidev:json-smart)
BuildRequires: mvn(net.thauvin.erik.urlencoder:urlencoder-lib-jvm)
BuildRequires: mvn(one.util:streamex)
BuildRequires: mvn(org.antlr:antlr4-runtime)
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.ant:ant-antlr)
BuildRequires: mvn(org.apache.ant:ant-apache-bcel)
BuildRequires: mvn(org.apache.ant:ant-apache-bsf)
BuildRequires: mvn(org.apache.ant:ant-apache-oro)
BuildRequires: mvn(org.apache.ant:ant-apache-regexp)
BuildRequires: mvn(org.apache.ant:ant-apache-resolver)
BuildRequires: mvn(org.apache.ant:ant-apache-xalan2)
BuildRequires: mvn(org.apache.ant:ant-commons-logging)
BuildRequires: mvn(org.apache.ant:ant-commons-net)
BuildRequires: mvn(org.apache.ant:ant-imageio)
BuildRequires: mvn(org.apache.ant:ant-jakartamail)
BuildRequires: mvn(org.apache.ant:ant-jdepend)
BuildRequires: mvn(org.apache.ant:ant-jmf)
BuildRequires: mvn(org.apache.ant:ant-jsch)
BuildRequires: mvn(org.apache.ant:ant-junit)
BuildRequires: mvn(org.apache.ant:ant-junit4)
BuildRequires: mvn(org.apache.ant:ant-junitlauncher)
BuildRequires: mvn(org.apache.ant:ant-launcher)
BuildRequires: mvn(org.apache.ant:ant-swing)
BuildRequires: mvn(org.apache.ant:ant-testutil)
BuildRequires: mvn(org.apache.ant:ant-xz)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(org.apache.groovy:groovy)
BuildRequires: mvn(org.apache.groovy:groovy-ant)
BuildRequires: mvn(org.apache.groovy:groovy-jsr223)
BuildRequires: mvn(org.apache.httpcomponents:httpclient)
BuildRequires: mvn(org.apache.httpcomponents:httpcore)
BuildRequires: mvn(org.apache.httpcomponents:httpmime)
BuildRequires: mvn(org.apache.ivy:ivy)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-to-slf4j)
BuildRequires: mvn(org.apache.lucene:lucene-analysis-common)
BuildRequires: mvn(org.apache.lucene:lucene-backward-codecs)
BuildRequires: mvn(org.apache.lucene:lucene-core)
BuildRequires: mvn(org.apache.lucene:lucene-facet)
BuildRequires: mvn(org.apache.lucene:lucene-highlighter)
BuildRequires: mvn(org.apache.lucene:lucene-memory)
BuildRequires: mvn(org.apache.lucene:lucene-queries)
BuildRequires: mvn(org.apache.lucene:lucene-queryparser)
BuildRequires: mvn(org.apache.lucene:lucene-sandbox)
BuildRequires: mvn(org.apache.maven.archetype:archetype-catalog)
BuildRequires: mvn(org.apache.maven.archetype:archetype-common)
BuildRequires: mvn(org.apache.maven.archetype:archetype-descriptor)
BuildRequires: mvn(org.apache.maven.indexer:indexer-core)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-api:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-connector-basic:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-impl:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-named-locks)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-named-locks:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-spi)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-spi:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-apache:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-file)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-file:2.0.26)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-transport-http)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires: mvn(org.apache.maven.resolver:maven-resolver-util:2.0.26)
BuildRequires: mvn(org.apache.maven.shared:maven-dependency-tree)
BuildRequires: mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires: mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires: mvn(org.apache.maven.wrapper:maven-wrapper)
BuildRequires: mvn(org.apache.maven:maven-aether-provider)
BuildRequires: mvn(org.apache.maven:maven-api-annotations:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-cli:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-core:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-di:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-metadata:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-model:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-plugin:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-settings:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-spi:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-toolchain:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-api-xml:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-artifact)
BuildRequires: mvn(org.apache.maven:maven-artifact:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-builder-support)
BuildRequires: mvn(org.apache.maven:maven-builder-support:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-cli:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-compat)
BuildRequires: mvn(org.apache.maven:maven-core)
BuildRequires: mvn(org.apache.maven:maven-core:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-di:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-embedder)
BuildRequires: mvn(org.apache.maven:maven-embedder:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-impl:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-jline:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-logging:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-model)
BuildRequires: mvn(org.apache.maven:maven-model-builder)
BuildRequires: mvn(org.apache.maven:maven-model-builder:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-model:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-plugin-api)
BuildRequires: mvn(org.apache.maven:maven-plugin-api:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-repository-metadata)
BuildRequires: mvn(org.apache.maven:maven-repository-metadata:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-resolver-provider)
BuildRequires: mvn(org.apache.maven:maven-settings)
BuildRequires: mvn(org.apache.maven:maven-settings-builder)
BuildRequires: mvn(org.apache.maven:maven-settings-builder:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-settings:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-support:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-toolchain-builder:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-toolchain-model:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-xml:4.0.0-rc-7)
BuildRequires: thrift
BuildRequires: mvn(org.apache.thrift:libthrift)
BuildRequires: mvn(org.apache.velocity:velocity-engine-core)
BuildRequires: mvn(org.apache.ws.commons.util:ws-commons-util)
BuildRequires: mvn(org.apache.xmlbeans:xmlbeans)
BuildRequires: mvn(org.apache.xmlrpc:xmlrpc-client)
BuildRequires: mvn(org.apache.xmlrpc:xmlrpc-common)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.assertj:assertj-swing)
BuildRequires: mvn(org.atteo:evo-inflector)
BuildRequires: mvn(org.bidib.com.github.markusbernhardt:proxy-vole)
BuildRequires: mvn(org.bouncycastle:bcpg-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires: mvn(org.carrot2:morfologik-fsa)
BuildRequires: mvn(org.carrot2:morfologik-fsa-builders)
BuildRequires: mvn(org.carrot2:morfologik-speller)
BuildRequires: mvn(org.carrot2:morfologik-stemming)
BuildRequires: mvn(org.checkerframework:checker-compat-qual)
BuildRequires: mvn(org.checkerframework:checker-qual)
BuildRequires: mvn(org.codehaus.jettison:jettison)
BuildRequires: mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires: mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires: mvn(org.codehaus.plexus:plexus-cipher)
BuildRequires: mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires: mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires: mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires: mvn(org.codehaus.plexus:plexus-sec-dispatcher)
BuildRequires: mvn(org.codehaus.plexus:plexus-sec-dispatcher:4.3.0)
BuildRequires: mvn(org.codehaus.plexus:plexus-utils)
BuildRequires: mvn(org.codehaus.plexus:plexus-xml)
BuildRequires: mvn(org.codehaus.woodstox:stax2-api)
BuildRequires: mvn(org.commonmark:commonmark)
BuildRequires: mvn(org.commonmark:commonmark-ext-autolink)
BuildRequires: mvn(org.commonmark:commonmark-ext-gfm-strikethrough)
BuildRequires: mvn(org.commonmark:commonmark-ext-gfm-tables)
BuildRequires: mvn(org.ec4j.core:ec4j-core)
BuildRequires: mvn(org.eclipse.aether:aether-api)
BuildRequires: mvn(org.eclipse.aether:aether-impl)
BuildRequires: mvn(org.eclipse.aether:aether-spi)
BuildRequires: mvn(org.eclipse.aether:aether-util)
BuildRequires: mvn(org.eclipse.jdt:ecj)
BuildRequires: mvn(org.eclipse.jgit:org.eclipse.jgit) >= 7.8.1
BuildRequires: mvn(org.eclipse.jgit:org.eclipse.jgit.ssh.apache)
BuildRequires: mvn(org.eclipse.jgit:org.eclipse.jgit.ssh.apache.agent)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.debug)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.jsonrpc)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.jsonrpc.debug)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires: mvn(org.eclipse.xtext:org.eclipse.xtext.xbase.lib)
BuildRequires: mvn(org.ehcache:sizeof)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.glassfish:javax.json)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(ch.randelshofer:fastdoubleparser)
BuildRequires: mvn(org.eclipse.angus:angus-activation)
BuildRequires: mvn(org.glassfish.jaxb:txw2)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.hdrhistogram:HdrHistogram)
BuildRequires: mvn(org.imgscalr:imgscalr-lib)
BuildRequires: mvn(org.jacoco:org.jacoco.agent)
BuildRequires: mvn(org.jacoco:org.jacoco.ant)
BuildRequires: mvn(org.jacoco:org.jacoco.core)
BuildRequires: mvn(org.jacoco:org.jacoco.report)
BuildRequires: mvn(org.java-websocket:Java-WebSocket)
BuildRequires: mvn(org.javadelight:delight-rhino-sandbox)
BuildRequires: mvn(org.jboss.spec.javax.xml.rpc:jboss-jaxrpc-api_1.1_spec)
BuildRequires: mvn(org.jctools:jctools-core)
BuildRequires: mvn(org.jdom:jdom2)
BuildRequires: mvn(org.jetbrains.androidx.navigationevent:navigationevent-compose-desktop)
BuildRequires: mvn(org.jetbrains.androidx.savedstate:savedstate-compose-desktop)
BuildRequires: mvn(org.jetbrains.compose.animation:animation-core-desktop)
BuildRequires: mvn(org.jetbrains.compose.animation:animation-desktop)
BuildRequires: mvn(org.jetbrains.compose.components:components-resources)
BuildRequires: mvn(org.jetbrains.compose.components:components-resources-desktop)
BuildRequires: mvn(org.jetbrains.compose.components:components-ui-tooling-preview-desktop)
BuildRequires: mvn(org.jetbrains.compose.foundation:foundation-desktop)
BuildRequires: mvn(org.jetbrains.compose.foundation:foundation-layout-desktop)
BuildRequires: mvn(org.jetbrains.compose.runtime:runtime-saveable-desktop)
BuildRequires: mvn(org.jetbrains.compose.swing:swing-ui)
BuildRequires: mvn(org.jetbrains.compose.swing:swing-ui-animation)
BuildRequires: mvn(org.jetbrains.compose.swing:swing-ui-foundation)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-geometry-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-graphics-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-skiko-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-text-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-unit-desktop)
BuildRequires: mvn(org.jetbrains.compose.ui:ui-util-desktop)
BuildRequires: mvn(org.jetbrains.diogen:diogen-analysis)
BuildRequires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-java)
BuildRequires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-kotlin:0.4.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-python-with-full-line)
BuildRequires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-sh:0.0.2)
BuildRequires: mvn(org.jetbrains.intellij.deps.completion:ngram-slp)
BuildRequires: mvn(org.jetbrains.intellij.deps.ift:git-learning-project)
BuildRequires: mvn(org.jetbrains.intellij.deps.jcef:jcef)
BuildRequires: mvn(org.jetbrains.intellij.deps.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.intellij.deps.kotlinx:kotlinx-coroutines-debug)
BuildRequires: mvn(org.jetbrains.intellij.deps.kotlinx:kotlinx-coroutines-guava)
BuildRequires: mvn(org.jetbrains.intellij.deps.kotlinx:kotlinx-coroutines-slf4j)
BuildRequires: mvn(org.jetbrains.intellij.deps.languagetool:language-en)
BuildRequires: mvn(org.jetbrains.intellij.deps.languagetool:languagetool-core)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-action-model:252.0.0)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-action-model:252.0.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-all-model:252.0.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-classes-model:252.0.0)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-classes-model:252.0.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-ec-model:252.0.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-file-model:252.0.0)
BuildRequires: mvn(org.jetbrains.intellij.deps.searchEverywhere.model:find-file-model:252.0.1)
BuildRequires: mvn(org.jetbrains.intellij.deps.winp:winp)
BuildRequires: mvn(org.jetbrains.intellij.deps:asm-all)
BuildRequires: mvn(org.jetbrains.intellij.deps:commons-imaging)
BuildRequires: mvn(org.jetbrains.intellij.deps:coverage-report)
BuildRequires: mvn(org.jetbrains.intellij.deps:debugger-memory-agent)
BuildRequires: mvn(org.jetbrains.intellij.deps:gradle-api)
BuildRequires: mvn(org.jetbrains.intellij.deps:ini4j)
BuildRequires: mvn(org.jetbrains.intellij.deps:intellij-coverage-agent)
BuildRequires: mvn(org.jetbrains.intellij.deps:intellij-coverage-reporter)
BuildRequires: mvn(org.jetbrains.intellij.deps:intellij-deps-java-atk-wrapper)
BuildRequires: mvn(org.jetbrains.intellij.deps:intellij-test-discovery-agent)
BuildRequires: mvn(org.jetbrains.intellij.deps:java-compatibility)
BuildRequires: mvn(org.jetbrains.intellij.deps:jb-jdi)
BuildRequires: mvn(org.jetbrains.intellij.deps:rwmutex-idea)
BuildRequires: mvn(org.jetbrains.intellij.deps:sa-jdwp)
BuildRequires: mvn(org.jetbrains.intellij.deps:scenebuilderkit)
BuildRequires: mvn(org.jetbrains.intellij.deps:sshj)
BuildRequires: mvn(org.jetbrains.intellij.deps:trove4j)
BuildRequires: mvn(org.jetbrains.intellij.plugins:structure-base)
BuildRequires: mvn(org.jetbrains.intellij.plugins:structure-intellij)
BuildRequires: mvn(org.jetbrains.intellij:blockmap)
BuildRequires: mvn(org.jetbrains.jediterm:jediterm-core)
BuildRequires: mvn(org.jetbrains.jediterm:jediterm-ui)
BuildRequires: mvn(org.jetbrains.jps:jps-javac-extension)
BuildRequires: mvn(org.jetbrains.kotlin:allopen-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:analysis-api-for-ide) >= 2.5.0
BuildRequires: mvn(org.jetbrains.kotlin:analysis-api-impl-base-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:analysis-api-k2-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:analysis-api-platform-interface-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:assignment-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:compose-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:js-plain-objects-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:jvm-abi-gen-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-build-tools-api)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-build-tools-cri-impl)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-build-tools-impl)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-common-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-fir-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-ir-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compiler-tests-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-dist-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-compose-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-daemon-client)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-dataframe-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin-idea)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin-idea-browser-debug)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin-idea-proto)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-statistics-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-jps-common-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-jps-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-jps-plugin-classpath)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-metadata-jvm)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-native-utils)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-script-runtime)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-scripting-common)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-scripting-compiler-impl)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-scripting-dependencies)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-scripting-jvm)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk7)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib-jdk8)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-tooling-core)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-util-io)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-util-klib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-util-klib-metadata)
BuildRequires: mvn(org.jetbrains.kotlin:kotlinx-serialization-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:lombok-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:low-level-api-fir-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:noarg-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:parcelize-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:sam-with-receiver-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:scripting-compiler-plugin-for-ide)
BuildRequires: mvn(org.jetbrains.kotlin:symbol-light-classes-for-ide)
BuildRequires: mvn(org.jetbrains.kotlinx:atomicfu-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-collections-immutable-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-swing)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-datetime-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-html-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-io-bytestring-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-io-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-cbor-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-io-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-protobuf-jvm)
BuildRequires: mvn(org.jetbrains.nativecerts:jvm-native-trusted-roots)
BuildRequires: mvn(org.jetbrains.pty4j:pty4j)
BuildRequires: mvn(org.jetbrains.runtime:jbr-api)
BuildRequires: mvn(org.jetbrains.skiko:skiko-awt)
BuildRequires: mvn(org.jetbrains.skiko:skiko-awt-runtime-linux-%skiko_arch)
BuildRequires: mvn(org.jetbrains.teamcity:serviceMessages)
BuildRequires: mvn(org.jetbrains.terminal:completion-db-with-extensions)
BuildRequires: mvn(org.jetbrains.terminal:completion-spec)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains:apple-notary-api-kotlin-client)
BuildRequires: mvn(org.jetbrains:jetCheck)
BuildRequires: mvn(org.jetbrains:markdown-jvm)
BuildRequires: mvn(org.jetbrains:marketplace-zip-signer)
BuildRequires: mvn(org.jline:jansi-core:4.4.6)
BuildRequires: mvn(org.jline:jline-builtins:4.4.6)
BuildRequires: mvn(org.jline:jline-console-ui:4.4.6)
BuildRequires: mvn(org.jline:jline-console:4.4.6)
BuildRequires: mvn(org.jline:jline-native:4.4.6)
BuildRequires: mvn(org.jline:jline-reader:4.4.6)
BuildRequires: mvn(org.jline:jline-shell:4.4.6)
BuildRequires: mvn(org.jline:jline-style:4.4.6)
BuildRequires: mvn(org.jline:jline-terminal-jni:4.4.6)
BuildRequires: mvn(org.jline:jline-terminal:4.4.6)
BuildRequires: mvn(org.jruby.jcodings:jcodings)
BuildRequires: mvn(org.jruby.joni:joni) >= 2.2.7
BuildRequires: mvn(org.json:json)
BuildRequires: mvn(org.jsoup:jsoup)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api:6.1.3)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine:6.1.3)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-commons)
BuildRequires: mvn(org.junit.platform:junit-platform-commons:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-engine:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-suite-api:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-suite-engine:6.1.3)
BuildRequires: mvn(org.junit.platform:junit-platform-suite:6.1.3)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine:6.1.3)
BuildRequires: mvn(org.languagetool:english-pos-dict)
BuildRequires: mvn(org.mozilla:rhino-runtime)
BuildRequires: mvn(org.nibor.autolink:autolink)
BuildRequires: mvn(org.opentest4j:opentest4j)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-analysis)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-tree)
BuildRequires: mvn(org.relaxng:jing)
BuildRequires: mvn(org.relaxng:trang)
BuildRequires: mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires: mvn(org.slf4j:jul-to-slf4j:2)
BuildRequires: mvn(org.slf4j:log4j-over-slf4j)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(org.slf4j:slf4j-jdk14:2)
BuildRequires: mvn(org.snakeyaml:snakeyaml-engine)
BuildRequires: mvn(org.sonatype.plexus:plexus-cipher)
BuildRequires: mvn(org.sonatype.plexus:plexus-sec-dispatcher)
BuildRequires: mvn(org.spdx:java-spdx-library)
BuildRequires: mvn(org.spdx:spdx-jackson-store)
BuildRequires: mvn(org.spdx:spdx-java-core)
BuildRequires: mvn(org.spdx:spdx-java-model-2_X)
BuildRequires: mvn(org.spdx:spdx-java-model-3_0)
BuildRequires: mvn(org.spdx:tools-java)
BuildRequires: mvn(org.spockframework:spock-core)
BuildRequires: mvn(org.testng:testng)
BuildRequires: mvn(org.tukaani:xz)
BuildRequires: mvn(org.webjars:jquery)
BuildRequires: mvn(org.xerial:sqlite-jdbc)
BuildRequires: mvn(org.yaml:snakeyaml)
BuildRequires: mvn(oro:oro)
BuildRequires: mvn(tech.units:indriya)
BuildRequires: mvn(tech.uom.lib:uom-lib-common)
BuildRequires: mvn(tools.jackson.core:jackson-core)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-toml)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires: mvn(tools.jackson.jr:jackson-jr-objects)
BuildRequires: mvn(tools.jackson.module:jackson-module-kotlin)
BuildRequires: mvn(wsdl4j:wsdl4j)
BuildRequires: mvn(xerces:xercesImpl)
BuildRequires: mvn(xml-resolver:xml-resolver)
BuildRequires: mvn(xmlpull:xmlpull)
%ifarch x86_64
BuildRequires: mvn(io.netty:netty-codec-native-quic::linux-x86_64:)
BuildRequires: mvn(io.netty:netty-tcnative-boringssl-static::linux-x86_64:)
BuildRequires: mvn(io.netty:netty-transport-native-epoll::linux-x86_64:)
%endif
%ifarch aarch64
BuildRequires: mvn(io.netty:netty-codec-native-quic::linux-aarch_64:)
BuildRequires: mvn(io.netty:netty-tcnative-boringssl-static::linux-aarch_64:)
BuildRequires: mvn(io.netty:netty-transport-native-epoll::linux-aarch_64:)
%endif


# These directory links are covered by explicit package dependencies.
%add_findreq_skiplist %_libdir/idea/jbr
%add_findreq_skiplist %_libdir/pycharm/jbr
%add_findreq_skiplist %_libdir/idea/plugins/jcef-plugin/jcef
%add_findreq_skiplist %_libdir/pycharm/plugins/jcef-plugin/jcef
%add_findreq_skiplist %_libdir/idea/plugins/maven-plugin/lib/maven3
%add_findreq_skiplist %_libdir/idea/plugins/webp/lib/libwebp.jar.jar

%add_findprov_skiplist %_libdir/pycharm/plugins/python-ce/helpers/*.py
%add_findreq_skiplist %_libdir/pycharm/plugins/python-ce/helpers/*.py

%description
IntelliJ Community provides the shared platform, language tooling and
build inputs used to package IntelliJ IDEA Community and PyCharm
Community for ALT.

%package -n idea-community
Summary: Java and Kotlin development with IntelliJ IDEA Community
Group: Development/Tools
URL: https://www.jetbrains.com/idea

Requires: jbr-runtime
Requires: fontconfig
Requires: fonts-ttf-dejavu
Requires: mvn(com.carrotsearch:hppc)
Requires: mvn(org.apache.groovy:groovy)
Requires: mvn(com.google.android:annotations)
Requires: mvn(com.google.api.grpc:proto-google-common-protos)
Requires: mvn(io.grpc:grpc-api)
Requires: mvn(io.grpc:grpc-context)
Requires: mvn(io.grpc:grpc-core)
Requires: mvn(io.grpc:grpc-kotlin-stub)
Requires: mvn(io.grpc:grpc-netty)
Requires: mvn(io.grpc:grpc-protobuf)
Requires: mvn(io.grpc:grpc-protobuf-lite)
Requires: mvn(io.grpc:grpc-stub)
Requires: mvn(io.grpc:grpc-util)
Requires: mvn(io.perfmark:perfmark-api)
Requires: mvn(org.codehaus.mojo:animal-sniffer-annotations)
Requires: libsqlite3
Requires: mvn(org.relaxng:jing)
Requires: mvn(org.relaxng:trang)
Requires: mvn(com.github.hypfvieh:dbus-java-core)
Requires: mvn(com.github.hypfvieh:dbus-java-transport-native-unixsocket)
Requires: mvn(com.sun.activation:jakarta.activation:1.2.2)
Requires: mvn(org.jetbrains.skiko:skiko-awt)
Requires: mvn(org.jetbrains.skiko:skiko-awt-runtime-linux-%skiko_arch)
Requires: libghostty
Requires: mvn(net.java.dev.jna:jna)
Requires: mvn(org.jetbrains.pty4j:pty4j)
Requires: mvn(ch.randelshofer:fastdoubleparser)
Requires: mvn(com.sun.istack:istack-commons-runtime)
Requires: mvn(jakarta.activation:jakarta.activation-api)
Requires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
Requires: mvn(org.eclipse.angus:angus-activation)
Requires: mvn(org.glassfish.jaxb:jaxb-core)
Requires: mvn(org.glassfish.jaxb:jaxb-runtime)
Requires: mvn(org.glassfish.jaxb:txw2)
Requires: mvn(tools.jackson.core:jackson-core)
Requires: libwebp-java
Requires: mvn(org.jetbrains.intellij.deps.jcef:jcef)
Requires: mvn(org.jetbrains.intellij.deps:intellij-deps-java-atk-wrapper)
Requires: mvn(com.jgoodies:jgoodies-forms)
Requires: mvn(org.jetbrains.intellij.deps:sa-jdwp)

Requires: mvn(ai.grazie:grazie-rule-engine)
Requires: mvn(ai.grazie:grazie-rules-core)
Requires: mvn(ai.grazie:grazie-rules-de)
Requires: mvn(ai.grazie:grazie-rules-en)
Requires: mvn(ai.grazie:grazie-rules-ru)
Requires: mvn(ai.grazie:grazie-rules-uk)
Requires: mvn(ai.grazie:grazie-rules-llm)
Requires: mvn(net.fellbaum:jemoji)
Requires: mvn(ai.grazie.nlp:nlp-common-jvm:0.9.12)
Requires: mvn(ai.grazie.spell:hunspell-en)
Requires: mvn(org.jetbrains.compose.runtime:runtime-saveable-desktop)
Requires: mvn(org.jetbrains.compose.ui:ui-skiko-desktop)
Requires: mvn(org.jetbrains.androidx.savedstate:savedstate-compose-desktop)
Requires: mvn(androidx.compose.runtime:runtime-annotation-jvm)
Requires: mvn(androidx.compose.runtime:runtime-desktop)
Requires: mvn(androidx.arch.core:core-common)
Requires: mvn(androidx.graphics:graphics-shapes-desktop)
Requires: mvn(androidx.lifecycle:lifecycle-runtime-compose-desktop)
Requires: mvn(androidx.lifecycle:lifecycle-viewmodel-desktop)
Requires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-kotlin:0.4.1)
Requires: mvn(org.jetbrains.intellij.deps.completion:completion-ranking-java)
Requires: maven
Requires: mvn(com.fasterxml.jackson.core:jackson-core)
Requires: mvn(org.apache.maven.archetype:archetype-catalog)
Requires: mvn(org.apache.maven.archetype:archetype-common)
Requires: mvn(org.apache.maven.archetype:archetype-descriptor)
Requires: mvn(org.apache.maven.indexer:indexer-core)
Requires: mvn(org.apache.maven.shared:maven-dependency-tree)
Requires: mvn(org.jdom:jdom2)
Requires: mvn(org.apache.lucene:lucene-analysis-common)
Requires: mvn(org.apache.lucene:lucene-backward-codecs)
Requires: mvn(org.apache.lucene:lucene-core)
Requires: mvn(org.apache.lucene:lucene-facet)
Requires: mvn(org.apache.lucene:lucene-highlighter)
Requires: mvn(org.apache.lucene:lucene-memory)
Requires: mvn(org.apache.lucene:lucene-queries)
Requires: mvn(org.apache.lucene:lucene-queryparser)
Requires: mvn(org.apache.lucene:lucene-sandbox)
Requires: mvn(com.esotericsoftware.kryo:kryo5)

%description -n idea-community
IntelliJ IDEA Community is an IDE for Java and Kotlin developers.
Navigate large codebases, use code completion and inspections, and
make changes with refactoring tools. Run and debug applications and
tests from the IDE.

%package -n pycharm-community
Summary: Python development with PyCharm Community
Group: Development/Tools
URL: https://www.jetbrains.com/pycharm

Requires: mvn(org.apache.xmlrpc:xmlrpc-client)
Requires: mvn(org.apache.xmlrpc:xmlrpc-common)
Requires: mvn(org.apache.ws.commons.util:ws-commons-util)
Requires: jbr-runtime
Requires: fontconfig
Requires: fonts-ttf-dejavu
Requires: mvn(com.google.android:annotations)
Requires: mvn(com.google.api.grpc:proto-google-common-protos)
Requires: mvn(io.grpc:grpc-api)
Requires: mvn(io.grpc:grpc-context)
Requires: mvn(io.grpc:grpc-core)
Requires: mvn(io.grpc:grpc-kotlin-stub)
Requires: mvn(io.grpc:grpc-netty)
Requires: mvn(io.grpc:grpc-protobuf)
Requires: mvn(io.grpc:grpc-protobuf-lite)
Requires: mvn(io.grpc:grpc-stub)
Requires: mvn(io.grpc:grpc-util)
Requires: mvn(io.perfmark:perfmark-api)
Requires: mvn(org.codehaus.mojo:animal-sniffer-annotations)
Requires: libsqlite3
Requires: mvn(axis:axis)
Requires: mvn(org.jboss.spec.javax.xml.rpc:jboss-jaxrpc-api_1.1_spec)
Requires: mvn(jakarta.xml.soap:jakarta.xml.soap-api:1.4.2)
Requires: mvn(wsdl4j:wsdl4j)
Requires: mvn(commons-discovery:commons-discovery)
Requires: mvn(org.relaxng:jing)
Requires: mvn(org.relaxng:trang)
Requires: mvn(com.github.hypfvieh:dbus-java-core)
Requires: mvn(com.github.hypfvieh:dbus-java-transport-native-unixsocket)
Requires: mvn(com.sun.activation:jakarta.activation:1.2.2)
Requires: mvn(org.jetbrains.skiko:skiko-awt)
Requires: mvn(org.jetbrains.skiko:skiko-awt-runtime-linux-%skiko_arch)
Requires: libghostty
Requires: mvn(net.java.dev.jna:jna)
Requires: mvn(org.jetbrains.pty4j:pty4j)
Requires: mvn(ch.randelshofer:fastdoubleparser)
Requires: mvn(com.sun.istack:istack-commons-runtime)
Requires: mvn(jakarta.activation:jakarta.activation-api)
Requires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
Requires: mvn(org.eclipse.angus:angus-activation)
Requires: mvn(org.glassfish.jaxb:jaxb-core)
Requires: mvn(org.glassfish.jaxb:jaxb-runtime)
Requires: mvn(org.glassfish.jaxb:txw2)
Requires: mvn(tools.jackson.core:jackson-core)
Requires: mvn(org.jetbrains.intellij.deps.jcef:jcef)
Requires: mvn(org.jetbrains.intellij.deps:intellij-deps-java-atk-wrapper)
Requires: mvn(com.jgoodies:jgoodies-forms)

Requires: mvn(ai.grazie:grazie-rule-engine)
Requires: mvn(ai.grazie:grazie-rules-core)
Requires: mvn(ai.grazie:grazie-rules-de)
Requires: mvn(ai.grazie:grazie-rules-en)
Requires: mvn(ai.grazie:grazie-rules-ru)
Requires: mvn(ai.grazie:grazie-rules-uk)
Requires: mvn(ai.grazie:grazie-rules-llm)
Requires: mvn(net.fellbaum:jemoji)
Requires: mvn(ai.grazie.nlp:nlp-common-jvm:0.9.12)
Requires: mvn(ai.grazie.spell:hunspell-en)
Requires: mvn(org.jetbrains.compose.runtime:runtime-saveable-desktop)
Requires: mvn(org.jetbrains.compose.ui:ui-skiko-desktop)
Requires: mvn(org.jetbrains.androidx.savedstate:savedstate-compose-desktop)
Requires: mvn(androidx.compose.runtime:runtime-annotation-jvm)
Requires: mvn(androidx.compose.runtime:runtime-desktop)
Requires: mvn(androidx.arch.core:core-common)
Requires: mvn(androidx.graphics:graphics-shapes-desktop)
Requires: mvn(androidx.lifecycle:lifecycle-runtime-compose-desktop)
Requires: mvn(androidx.lifecycle:lifecycle-viewmodel-desktop)
Requires: mvn(ai.catboost:catboost-prediction)
Requires: mvn(ai.catboost:catboost-common)
Requires: mvn(com.jetbrains.mlapi:mlapi-catboost)
Requires: mvn(com.jetbrains.mlapi:mlapi-core)
Requires: mvn(completion.ml.python.features:ml-completion-prev-exprs-models)
Requires: mvn(com.jetbrains.ml.models:python-imports-ranking-model)
Requires: mvn(com.esotericsoftware.kryo:kryo5)

%description -n pycharm-community
PyCharm Community is an IDE for Python developers. Edit and navigate
projects with code completion, inspections and refactoring. Choose
a Python interpreter, then run and debug scripts, applications and
tests from the IDE.

%prep
%__python3 %SOURCE8 verify %SOURCE22 %_sourcedir
%setup -q -a 1
mv intellij-android android
mkdir -p platform/sqlite/sqlite
tar -xf %SOURCE15 -C platform/sqlite/sqlite --strip-components=1
%autopatch -p1

thrift -r --gen java:generated_annotations=undated -out python/gen \
    python/helpers/pydev/pydev_console/console.thrift
# Both installer implementations read the matching library from the system RPM.
mkdir -p .alt
webp_jar=$(rpm -ql libwebp-java | sed -n '\|/libwebp\.jar$|p')
test -f "$webp_jar"
printf '%%s\n' "$webp_jar" > .alt/webp-jar.path
install -m644 "$webp_jar" plugins/webp/lib/libwebp.jar
mkdir -p .alt/webp/Linux-%webp_archive_arch
cp -p %_libdir/libwebp/libwebp_jni.so .alt/webp/Linux-%webp_archive_arch/
tar --sort=name --mtime=@0 --owner=0 --group=0 -C .alt/webp -czf plugins/webp/lib/libwebp.tar.gz Linux-%webp_archive_arch
%__python3 %SOURCE11 %SOURCE12
jdk_javac=$(rpm -ql jbr-build-jdk | awk '/\/bin\/javac$/{print}')
test -x "$jdk_javac"
PATH="$(dirname "$jdk_javac"):$PATH" bash %SOURCE13 \
    xml/relaxng/lib/rngom-src.zip "$(xmvn-resolve org.relaxng:jing)" \
    xml/relaxng/lib/rngom-20051226-patched.jar

mkdir -p .alt
tar -xzf %SOURCE19 -C .alt
tar -xzf %SOURCE21 -C .alt
cp -rL %_datadir/bazel/rules/rules_jvm_external .alt/rules_jvm_external
patch --batch --fuzz=0 -p1 -d .alt/rules_jvm_external < %SOURCE16
unzip -Z1 "$(xmvn-resolve com.google.guava:guava)" | grep -Fx \
    com/google/common/util/concurrent/ListenableFuture.class
cp -r %_datadir/bazel/rules/protobuf .alt/protobuf
patch --batch --fuzz=0 -p1 -d .alt/protobuf < %SOURCE17
ln -s %_bindir/protoc .alt/protobuf/alt-system-protoc
for artifact in protobuf-java protobuf-java-util; do
    ln -s "$(xmvn-resolve com.google.protobuf:$artifact)" ".alt/protobuf/alt-system-$artifact.jar"
done
bazel_root=$(mktemp -d "%_tmppath/%name-bazel.XXXXXXXX")
printf '%%s\n' "$bazel_root" > .alt/bazel-root
%__python3 %SOURCE8 stage %SOURCE22 %_sourcedir .alt "$bazel_root/cache/repos/v1"
%__python3 %SOURCE10 .alt/kotlin

%build
pydev_attach=python/helpers/pydev/pydevd_attach_to_process/linux_and_mac/attach.cpp
g++ %optflags -fPIC -shared %{?pydev_attach_flags} %{?__global_ldflags} \
    -o .alt/attach_linux_%fsnotifier_arch.so "$pydev_attach"

sqlite_jdk=$(rpm -ql jbr-build-jdk | sed -n 's|/bin/javac$||p')
test -x "$sqlite_jdk/bin/jar"
sqlite_carrier="$PWD/.alt/sqlite-native"
sqlite_dir="$sqlite_carrier/sqlite/linux-%_target_cpu"
mkdir -p "$sqlite_dir"
cc %optflags -fPIC -shared -Wl,-z,defs %{?__global_ldflags} \
    -I"$sqlite_jdk/include" -I"$sqlite_jdk/include/linux" \
    -o "$sqlite_dir/libsqliteij.so" platform/sqlite/sqlite/NativeDB.c -lsqlite3
strip --strip-unneeded "$sqlite_dir/libsqliteij.so"
printf '%%s' "$(sha256sum "$sqlite_dir/libsqliteij.so" | cut -d' ' -f1)" > "$sqlite_dir/libsqliteij.so.sha256"
"$sqlite_jdk/bin/jar" --create --no-manifest --date=1980-01-01T00:00:02Z \
    --file=libraries/sqlite-native/lib/sqliteij-linux-native.jar -C "$sqlite_carrier" sqlite

(
    cd native/fsNotifier/linux
    CC=gcc CFLAGS="%optflags" LDFLAGS="" ./make.sh "%idea_build"
)
install -m755 native/fsNotifier/linux/fsnotifier bin/linux/%fsnotifier_arch/fsnotifier

bash %SOURCE20 "$PWD" "$PWD/.alt/vendor" "$PWD/.alt/installer-native" \
    "$PWD/.alt/notices"
%__python3 %SOURCE18 build/dependencies/dependencies.properties .alt/installer-maven
installer_inputs="$PWD/.alt/installer-maven/preloaded-downloads.tsv"
installer_inputs="$installer_inputs,$PWD/.alt/installer-native/preloaded-downloads.tsv"
install -d .alt/system-native
ln -s %_libdir/libghostty-vt.so.0 .alt/system-native/libghostty-vt.so

run_product()
{
    bash %SOURCE7 run "$1" -- \
        --jvm_flag=-Dbuild.number="$2" \
        --jvm_flag=-Dintellij.build.target.os=linux \
        --jvm_flag=-Dintellij.build.target.arch=%idea_arch \
        --jvm_flag=-Dintellij.build.system.webp.jni=%_libdir/libwebp/libwebp_jni.so \
        --jvm_flag=-Dintellij.build.system.maven.home=%_datadir/maven \
        --jvm_flag=-Dintellij.build.system.ghostty.vt="$PWD/.alt/system-native/libghostty-vt.so" \
        --jvm_flag=-Dintellij.build.system.jna.jni=%_libdir/jna/libjnidispatch.so \
        --jvm_flag=-Dintellij.build.download.preloaded.manifest="$installer_inputs" \
        --jvm_flag=-Dintellij.build.download.preloaded.only=true \
        --jvm_flag=-Dintellij.build.linux.system.runtime=true \
        --jvm_flag=-Dintellij.build.non.bundled.plugin.dirs.to.include=none \
        --jvm_flag=-Dintellij.build.skip.build.steps=maven_artifacts \
        --jvm_flag=-Dorg.spdx.useJARLicenseInfoOnly=true \
        --jvm_flag=-Dintellij.build.output.root="$PWD/.alt/$3"
}
run_product //build:i_build_target %idea_build idea-product
run_product //python/build:i_build_target %pycharm_build pycharm-product

%install
runtime_java=$(rpm -ql jbr-runtime | awk '/\/bin\/java$/{print}')
test -x "$runtime_java"
system_jbr=$(dirname "$(dirname "$runtime_java")")
webp_jar=$(cat .alt/webp-jar.path)
bazel_root=$(cat .alt/bazel-root)
external=$(find "$bazel_root" -mindepth 2 -maxdepth 2 -type d -name external)
test -d "$external"
install -d %buildroot%_bindir %buildroot%_desktopdir %buildroot%_iconsdir/hicolor/128x128/apps

install_product()
{
    product=$1
    archive=$(find "$2" -type f -name "$3-no-jbr%{?archive_arch_suffix}.tar.gz")
    test -f "$archive"
    root=%buildroot%_libdir/"$product"
    install -d "$root"
    tar -xzf "$archive" --strip-components=1 -C "$root"
    test -x "$root/bin/$product"
    if [ "$product" = pycharm ]; then
        python_helpers="$root/plugins/python-ce/helpers"
        pydev_attach_dir="$python_helpers/pydev/pydevd_attach_to_process"
        rm -f -- "$pydev_attach_dir"/attach_linux_*.so
        native_attach=attach_linux_%fsnotifier_arch.so
        install -m755 ".alt/$native_attach" "$pydev_attach_dir/$native_attach"
        rm -f -- "$python_helpers/coveragepy_old/coverage/"tracer.cpython-*.so
    fi
    skiko_so=libskiko-linux-%skiko_arch.so
    skiko_native="$root/plugins/platform-compose-plugin/lib/skiko-awt-runtime-all/$skiko_so"
    skiko_jar=$(xmvn-resolve org.jetbrains.skiko:skiko-awt-runtime-linux-%skiko_arch)
    unzip -p "$skiko_jar" "$skiko_so" | cmp - "$skiko_native"
    test -f %_libdir/skiko/"$skiko_so"
    ln -sf %_libdir/skiko/"$skiko_so" "$skiko_native"
    sqlite_native=$(find "$root/plugins" -path "*/lib/native/linux-%_target_cpu/libsqliteij.so" -type f)
    test -f "$sqlite_native"
    cmp "$sqlite_native" "$PWD/.alt/sqlite-native/sqlite/linux-%_target_cpu/libsqliteij.so"
    jna_native="$root/plugins/jna-plugin/lib/jna/%fsnotifier_arch/libjnidispatch.so"
    cmp "$jna_native" %_libdir/jna/libjnidispatch.so
    ln -sf %_libdir/jna/libjnidispatch.so "$jna_native"
    pty4j_path=linux/%pty4j_arch/libpty.so
    pty4j_native="$root/plugins/pty4j-plugin/lib/pty4j/$pty4j_path"
    pty4j_system=%_jnidir/pty4j/"$pty4j_path"
    pty4j_id=$(LC_ALL=C readelf -n "$pty4j_native" | sed -n 's/^.*Build ID: //p')
    test -n "$pty4j_id"
    test "$pty4j_id" = "$(LC_ALL=C readelf -n "$pty4j_system" | sed -n 's/^.*Build ID: //p')"
    ln -sf "$pty4j_system" "$pty4j_native"
    test -f "$root/product-info.json"
    ln -s "$system_jbr" "$root/jbr"
    test -f "$root/plugins/jcef-plugin/lib/jcef-plugin.jar"
    test -r %_libdir/jetbrains-jcef/libjcef.so
    test -x %_libdir/jetbrains-jcef/jcef_helper
    test -x %_libdir/jetbrains-jcef/cef_server
    ln -s %_libdir/jetbrains-jcef "$root/plugins/jcef-plugin/jcef"
    if [ "$product" = idea ]; then
        webp_libdir="$root/plugins/webp/lib"
        webp_jni="$webp_libdir/libwebp/linux/%fsnotifier_arch/libwebp_jni.so"
        test -f "$webp_jni"
        cmp "$webp_jni" %_libdir/libwebp/libwebp_jni.so
        ln -sf %_libdir/libwebp/libwebp_jni.so "$webp_jni"
    fi
    for ghostty_native in "$root"/plugins/*/libghostty-vt/linux-%_target_cpu/libghostty-vt.so; do
        test -f "$ghostty_native"
        cmp "$ghostty_native" %_libdir/libghostty-vt.so.0
        ln -sf %_libdir/libghostty-vt.so.0 "$ghostty_native"
    done
    if [ "$product" = idea ]; then
        maven_home="$root/plugins/maven-plugin/lib/maven3"
        test -x "$maven_home/bin/mvn"
        rm -r -- "$maven_home"
        ln -s %_datadir/maven "$maven_home"
    fi
    %__python3 %SOURCE9 "$external" "$root" .alt/git-jar-receipts .alt/installer-maven
    %__python3 %SOURCE14 "$root" "$webp_jar"
    ln -s %_libdir/"$product"/bin/"$product" %buildroot%_bindir/"$product"
    install -m644 "$4" %buildroot%_iconsdir/hicolor/128x128/apps/"$product".png
    cat > %buildroot%_desktopdir/"$product".desktop <<EOF
[Desktop Entry]
Type=Application
Name=$5
Exec=%_bindir/$product %%F
Icon=$product
Terminal=false
Categories=Development;IDE;
EOF
}
install_product idea .alt/idea-product ideaIC-%idea_build \
    build/idea-community-images/linux/product_128.png 'IntelliJ IDEA'
install_product pycharm .alt/pycharm-product pycharmPC-%pycharm_build \
    python/build/images/linux/product_128.png PyCharm

install -Dm644 %SOURCE23 \
    %buildroot%_datadir/metainfo/com.jetbrains.intellij.idea.community.metainfo.xml
install -Dm644 %SOURCE24 \
    %buildroot%_datadir/metainfo/com.jetbrains.pycharm.community.metainfo.xml

%files -n idea-community
%_libdir/idea/
%_bindir/idea
%_desktopdir/idea.desktop
%_datadir/metainfo/com.jetbrains.intellij.idea.community.metainfo.xml
%_iconsdir/hicolor/128x128/apps/idea.png

%files -n pycharm-community
%_libdir/pycharm/
%_bindir/pycharm
%_desktopdir/pycharm.desktop
%_datadir/metainfo/com.jetbrains.pycharm.community.metainfo.xml
%_iconsdir/hicolor/128x128/apps/pycharm.png

%changelog
* Wed Dec 23 2026 Ivan Khanas <xeno@altlinux.org> 2026.3.1-alt1
- New version.

* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 2026.3.0.1-alt1
- Initial build for ALT.
