using UnrealBuildTool;

public class NightshiftCityTarget : TargetRules
{
    public NightshiftCityTarget(TargetInfo target) : base(target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.Latest;
        IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
        ExtraModuleNames.Add("NightshiftCity");
    }
}
