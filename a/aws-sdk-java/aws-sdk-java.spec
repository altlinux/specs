%define _unpackaged_files_terminate_build 1

%global sdk_modules \
    accessanalyzer account acm acmpca all amplify amplifybackend \
    amplifyuibuilder api-gateway apigatewaymanagementapi apigatewayv2 appconfig \
    appconfigdata appfabric appflow appintegrations applicationautoscaling \
    applicationcostprofiler applicationinsights applicationsignals appmesh \
    appregistry apprunner appstream appsync apptest arczonalshift artifact \
    athena auditmanager augmentedairuntime autoscaling autoscalingplans b2bi \
    backup backupgateway batch bcmdataexports bedrock bedrockagent \
    bedrockagentruntime bedrockruntime billingconductor bom braket budgets \
    chatbot chime chimesdkidentity chimesdkmediapipelines chimesdkmeetings \
    chimesdkmessaging chimesdkvoice cleanrooms cleanroomsml cloud9 \
    cloudcontrolapi clouddirectory cloudformation cloudfront cloudhsm \
    cloudhsmv2 cloudsearch cloudtrail cloudtraildata cloudwatch \
    cloudwatchevidently cloudwatchmetrics cloudwatchrum codeartifact codebuild \
    codecommit codeconnections codedeploy codeguruprofiler codegurureviewer \
    codegurusecurity codepipeline codestar codestarconnections \
    codestarnotifications cognitoidentity cognitoidp cognitosync comprehend \
    comprehendmedical computeoptimizer config connect connectcampaign \
    connectcases connectcontactlens connectparticipant connectwisdom \
    controlcatalog controltower core costandusagereport costexplorer \
    costoptimizationhub customerprofiles dataexchange datapipeline datasync \
    datazoneexternal dax deadline detective devicefarm devopsguru directconnect \
    directory discovery dlm dms docdb docdbelastic drs dynamodb ebs ec2 \
    ec2instanceconnect ecr ecrpublic ecs efs eks eksauth elasticache \
    elasticbeanstalk elasticinference elasticloadbalancing \
    elasticloadbalancingv2 elasticsearch elastictranscoder emr emrcontainers \
    emrserverless entityresolution eventbridge events finspace finspacedata fis \
    fms forecast forecastquery frauddetector freetier fsx gamelift glacier \
    globalaccelerator glue gluedatabrew greengrass greengrassv2 groundstation \
    guardduty health healthlake iam iamrolesanywhere identitystore imagebuilder \
    importexport inspector inspector2 inspectorscan internetmonitor iot \
    iot1clickdevices iot1clickprojects iotanalytics iotdeviceadvisor iotevents \
    ioteventsdata iotfleethub iotfleetwise iotjobsdataplane iotsecuretunneling \
    iotsitewise iotthingsgraph iottwinmaker iotwireless ivs ivschat ivsrealtime \
    jmespath-java kafka kafkaconnect kendra kendraranking keyspaces kinesis \
    kinesisanalyticsv2 kinesisvideo kinesisvideosignalingchannels \
    kinesisvideowebrtcstorage kms lakeformation lambda launchwizard lex \
    lexmodelbuilding lexmodelsv2 lexruntimev2 licensemanager \
    licensemanagerlinuxsubscriptions licensemanagerusersubscriptions lightsail \
    location logs lookoutequipment lookoutforvision lookoutmetrics \
    machinelearning macie2 mailmanager mainframemodernization managedblockchain \
    managedblockchainquery managedgrafana marketplaceagreement \
    marketplacecatalog marketplacecommerceanalytics marketplacedeployment \
    marketplaceentitlement marketplacemeteringservice mechanicalturkrequester \
    mediaconnect mediaconvert medialive mediapackage mediapackagev2 \
    mediapackagevod mediastore mediastoredata mediatailor medicalimaging \
    memorydb mgn migrationhub migrationhubconfig migrationhuborchestrator \
    migrationhubrefactorspaces migrationhubstrategyrecommendations models mq \
    mwaa neptune neptunedata networkfirewall networkmanager networkmonitor \
    nimblestudio oam omics opensdk opensearch opensearchserverless opsworks \
    opsworkscm organizations osis outposts panorama paymentcryptography \
    paymentcryptographydata pcaconnectorad pcaconnectorscep personalize \
    personalizeevents personalizeruntime pi pinpoint pinpointemail \
    pinpointsmsvoice pinpointsmsvoicev2 pipes polly pricing private5g \
    prometheus proton qapps qbusiness qconnect qldb qldbsession quicksight ram \
    rds rdsdata recyclebin redshift redshiftdataapi redshiftserverless \
    rekognition repostspace resiliencehub resourceexplorer2 resourcegroups \
    resourcegroupstaggingapi robomaker route53 route53profiles \
    route53recoverycluster route53recoverycontrolconfig \
    route53recoveryreadiness route53resolver s3 s3control s3outposts sagemaker \
    sagemakeredgemanager sagemakerfeaturestoreruntime sagemakergeospatial \
    sagemakermetrics sagemakerruntime savingsplans scheduler schemas \
    secretsmanager securityhub securitylake serverlessapplicationrepository \
    servermigration servicecatalog servicediscovery servicequotas ses sesv2 \
    shield signer simpledb simpleworkflow simspaceweaver snowball \
    snowdevicemanagement sns sqs ssm ssmcontacts ssmincidents ssmsap sso \
    ssoadmin ssooidc stepfunctions storagegateway sts supplychain support \
    supportapp synthetics taxsettings textract timestreaminfluxdb \
    timestreamquery timestreamwrite tnb transcribe transfer translate \
    trustedadvisor verifiedpermissions voiceid vpclattice waf wafv2 \
    wellarchitected workdocs worklink workmail workmailmessageflow workspaces \
    workspacesthinclient workspacesweb xray

%define sdk_files() %files %1 -f .mfiles-%1
%define sdk_package() \
%package %1 \
Summary: AWS SDK for Java - %1 \
Group: Development/Java \
%description %1 \
The %1 module of the AWS SDK for Java. \
%{nil}

Name: aws-sdk-java
Version: 1.12.797
Release: alt1

Summary: AWS SDK for Java
License: Apache-2.0
Group: Development/Java
URL: https://aws.amazon.com/sdk-for-java/
VCS: https://github.com/aws/aws-sdk-java.git

Source0: %name-%version.tar
Patch0: %name-mockito.patch
Patch1: %name-client-distribution.patch
Patch2: %name-no-jaxb-compile-api.patch
Patch3: %name-mockito-modern-args.patch
Patch4: %name-modern-test-apis.patch
Patch5: %name-test-fixtures.patch
Patch6: %name-tls-test-setup.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: rpm-build-java
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-cbor)
BuildRequires: mvn(commons-codec:commons-codec)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(io.netty:netty-codec-http)
BuildRequires: mvn(io.netty:netty-handler)
BuildRequires: mvn(com.sun.mail:javax.mail)
BuildRequires: mvn(joda-time:joda-time)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(log4j:log4j)
BuildRequires: mvn(nl.jqno.equalsverifier:equalsverifier)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.httpcomponents:httpclient)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires: mvn(org.codehaus.plexus:plexus-utils)
BuildRequires: mvn(org.easymock:easymock)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.mockito:mockito-core)

%description
The AWS SDK for Java provides service clients and the core runtime for Amazon Web Services.

# ALT command expansions have a limited buffer; expand module ranges separately.
%{expand:%(modules="%sdk_modules"; for module in $modules; do
    if [ -z "${module##[a-m]*}" ]; then echo "%%sdk_package $module"; fi
done)}
%{expand:%(modules="%sdk_modules"; for module in $modules; do
    if [ -z "${module##[n-z]*}" ]; then echo "%%sdk_package $module"; fi
done)}

%prep
%setup
%autopatch -p1

# Generated source markers are compile-time metadata only. Java 21 no longer
# supplies javax.annotation.Generated; remove only that import and annotation.
for src in aws-java-sdk-*/src/main/java; do
    [ -d "$src" ] || continue
    find "$src" -type f -name '*.java' -exec sed -i \
        -e '/^[[:space:]]*import javax\.annotation\.Generated;[[:space:]]*$/d' \
        -e '/^[[:space:]]*@Generated.*[[:space:]]*$/d' {} +
done

# JDK 14+ implicitly imports java.lang.Record. Explicitly import each SDK
# model Record into generated sources that wildcard-import that model package.
for model_file in $(find aws-java-sdk-*/src/main/java -path '*/model/Record.java'); do
    module_root=$(printf '%s' "$model_file" | sed 's#/src/main/java/.*$##')
    java_root=$module_root/src/main/java
    relative=$(printf '%s' "$model_file" | sed "s#^$java_root/##")
    model_fqn=$(printf '%s' "$relative" | sed -e 's/\.java$//' -e 's#/#.#g')
    model_package=$(printf '%s' "$model_fqn" | sed 's/Record$//')
    wildcard_import="import ${model_package}*;"
    explicit_import="import ${model_fqn};"
    for java_file in $(find "$java_root" -type f -name '*.java'); do
        grep -Fqx "$wildcard_import" "$java_file" || continue
        grep -Eq '(^|[^[:alnum:]_$])Record([^[:alnum:]_$]|$)' "$java_file" || continue
        grep -Fqx "$explicit_import" "$java_file" && continue
        temporary="$java_file.phase2-tmp"
        awk -v wildcard="$wildcard_import" -v explicit="$explicit_import" '$0 == wildcard { print; print explicit; next } { print }' "$java_file" > "$temporary"
        mv "$temporary" "$java_file"
    done
done

%pom_change_dep javax.mail:javax.mail-api com.sun.mail:javax.mail \
    aws-java-sdk-ses

%pom_change_dep -r org.mockito:mockito-all org.mockito:mockito-core
%pom_change_dep -r org.hamcrest:hamcrest-all org.hamcrest:hamcrest

%mvn_package :::sources: __noinstall
%mvn_package :aws-java-sdk-pom
%mvn_package :aws-java-sdk all
%mvn_package :aws-java-sdk-{*} @1

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt NOTICE.txt

%{expand:%(modules="%sdk_modules"; for module in $modules; do
    if [ -z "${module##[a-m]*}" ]; then echo "%%sdk_files $module"; fi
done)}
%{expand:%(modules="%sdk_modules"; for module in $modules; do
    if [ -z "${module##[n-z]*}" ]; then echo "%%sdk_files $module"; fi
done)}

%changelog
* Tue Nov 17 2026 Ivan Khanas <xeno@altlinux.org> 1.12.797-alt1
- New version.

* Wed Oct 21 2026 Evgeniy Serov <scala@altlinux.org> 1.11.3-alt2_7jpp8.c10f2.1
- Fix build with jackson 2.22.
- Build with jpackage-default and add jaxb dependency.

* Thu Jul 01 2021 Igor Vlasenko <viy@altlinux.org> 1.11.3-alt2_7jpp8
- build w/o javadoc (out of memory on i586)

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 1.11.3-alt1_7jpp8
- new version

* Sun Apr 15 2018 Igor Vlasenko <viy@altlinux.ru> 1.11.3-alt1_5jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 1.11.3-alt1_4jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 1.11.3-alt1_3jpp8
- new jpp release

* Mon Dec 19 2016 Igor Vlasenko <viy@altlinux.ru> 1.11.3-alt1_2jpp8
- new version
