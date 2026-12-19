using UnrealBuildTool;

public class NightshiftCityEditorTarget : TargetRules
{
    public NightshiftCityEditorTarget(TargetInfo target) : base(target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.Latest;
        IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
        ExtraModuleNames.Add("NightshiftCity");
    }
}
