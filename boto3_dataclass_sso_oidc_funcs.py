"""مولّد تلقائياً — مكتبة boto3_dataclass_sso_oidc لـ APL.

مكتبة boto3_dataclass_sso_oidc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boto3_dataclass_sso_oidc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTO3_DATACLASS_SSO_OIDC_FUNCS = {
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_اكسيس_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.accessToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_توكين_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.tokenType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_ريفريش_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.refreshToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_يد_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.idToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريسبونس_ينتهي_ين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenResponse.expiresIn",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_جرانت_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.grantType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_ديفيك_كود": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.deviceCode",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_ريديريكت_وري": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.redirectUri",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_ريفريش_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.refreshToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_سكوب": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.scope",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_كلينت_سيكريت": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.clientSecret",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_كلينت_يد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.clientId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_كود": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.code",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_كود_فيريفير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.codeVerifier",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ريكويست_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenRequest.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_اكسيس_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.accessToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_اوس_اديتيونال_ديتيلس": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.awsAdditionalDetails",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_توكين_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.tokenType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_ريفريش_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.refreshToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_سكوب": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.scope",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_يد_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.idToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_يسويد_توكين_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.issuedTokenType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريسبونس_ينتهي_ين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMResponse.expiresIn",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_اسيرتيون": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.assertion",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_جرانت_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.grantType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_ريديريكت_وري": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.redirectUri",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_ريفريش_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.refreshToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_ريكويستيد_توكين_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.requestedTokenType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_سكوب": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.scope",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_سوبجيكت_توكين": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.subjectToken",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_سوبجيكت_توكين_نوع": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.subjectTokenType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_كلينت_يد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.clientId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_كود": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.code",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_كود_فيريفير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.codeVerifier",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_إنشاء_توكين_ويث_IAM_ريكويست_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.CreateTokenWithIAMRequest.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_اوس_اديتيونال_ديتيلس": "boto3_dataclass_sso_oidc.type_defs.AwsAdditionalDetails",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_اوس_اديتيونال_ديتيلس_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.AwsAdditionalDetails.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_اوس_اديتيونال_ديتيلس_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.AwsAdditionalDetails.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_اوس_اديتيونال_ديتيلس_يدينتيتي_كونتيكست": "boto3_dataclass_sso_oidc.type_defs.AwsAdditionalDetails.identityContext",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ديفيك_كود": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.deviceCode",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_فيريفيكاتيون_وري": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.verificationUri",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_فيريفيكاتيون_وري_كومبليت": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.verificationUriComplete",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_وسير_كود": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.userCode",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ينتهي_ين": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.expiresIn",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريسبونس_ينتيرفال": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationResponse.interval",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست_بدء_ورل": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest.startUrl",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست_كلينت_سيكريت": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest.clientSecret",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست_كلينت_يد": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest.clientId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_بدء_ديفيك_اوثوريزاتيون_ريكويست_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.StartDeviceAuthorizationRequest.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_اوثوريزاتيون_يندبوينت": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.authorizationEndpoint",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_توكين_يندبوينت": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.tokenEndpoint",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_ريسبونس_ميتاداتا": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.ResponseMetadata",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_كلينت_سيكريت": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.clientSecret",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_كلينت_سيكريت_ينتهي_عند": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.clientSecretExpiresAt",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_كلينت_يد": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.clientId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_كلينت_يد_يسويد_عند": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.clientIdIssuedAt",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريسبونس_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.RegisterClientResponse.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_جرانت_أنواع": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.grantTypes",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_ريديريكت_وريس": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.redirectUris",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_سكوبيس": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.scopes",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_كلينت_اسم": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.clientName",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_كلينت_نوع": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.clientType",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_يسوير_ورل": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.issuerUrl",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريجيستير_كلينت_ريكويست_ينتيتليد_ابليكاتيون_ارن": "boto3_dataclass_sso_oidc.type_defs.RegisterClientRequest.entitledApplicationArn",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_HTTP_ستاتوس_كود": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.HTTPStatusCode",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_HTTP_هيديرس": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.HTTPHeaders",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_إعادة_محاولة_محاولات": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.RetryAttempts",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_ريكويست_يد": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.RequestId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_ماك_كثير": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.make_many",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_ماك_واحد": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.make_one",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_ريسبونس_ميتاداتا_هوست_يد": "boto3_dataclass_sso_oidc.type_defs.ResponseMetadata.HostId",
    "بوتو_3_داتاكلاس_سو_ويدك_نوع_ديفس_فيلد": "boto3_dataclass_sso_oidc.type_defs.field",
}

BOTO3_DATACLASS_SSO_OIDC_CONSTS = {
}

IMPORT_MODULES = ['boto3_dataclass_sso_oidc', 'boto3_dataclass_sso_oidc.caster', 'boto3_dataclass_sso_oidc.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:boto3_dataclass_sso_oidc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTO3_DATACLASS_SSO_OIDC_HELP = [
    "# boto3_dataclass_sso_oidc - مكتبة boto3_dataclass_sso_oidc للغة APL",
]

_BOTO3_DATACLASS_SSO_OIDC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boto3_dataclass_sso_oidc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTO3_DATACLASS_SSO_OIDC_CONSTS:
        return BOTO3_DATACLASS_SSO_OIDC_CONSTS[word]
    if word in BOTO3_DATACLASS_SSO_OIDC_FUNCS:
        return BOTO3_DATACLASS_SSO_OIDC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTO3_DATACLASS_SSO_OIDC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTO3_DATACLASS_SSO_OIDC_TOKEN.sub(_boto3_dataclass_sso_oidc_replace, text)
