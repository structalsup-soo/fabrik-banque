-- Glutton09Config — how GLUTTON-09 is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local ACID = Color3.fromRGB(156, 255, 58)
local ACID_DEEP = Color3.fromRGB(53, 122, 28)
local ALARM = Color3.fromRGB(255, 58, 46)
local STEAM = Color3.fromRGB(206, 214, 200)

local function hoseSpit(bone: string)
	return {
		Bone = bone,
		On = true,
		Props = {
			Rate = 5,
			Lifetime = NumberRange.new(0.4, 0.9),
			Speed = NumberRange.new(1.5, 3.5),
			Size = NumberSequence.new(0.16, 0.05),
			Color = ColorSequence.new(ACID),
			SpreadAngle = Vector2.new(18, 18),
			Acceleration = Vector3.new(0, -18, 0),
			LightEmission = 0.5,
			Transparency = NumberSequence.new(0.1, 0.7),
		},
	}
end

return {
	Fades = {
		Idle = 0.3,
		Move = 0.22,
		Charge = 0.14,
		TurnL = 0.18,
		TurnR = 0.18,
		Attack = 0.1,
		Attack2 = 0.1,
		Hit = 0.05,
		Death = 0.12,
		Special = 0.14,
	},
	Loops = { "Idle", "Move", "Charge" },
	Locomotion = { Idle = "Idle", Move = "Move", Fast = "Charge" },
	Death = { Clip = "Death", ExtinguishAt = 70, Fade = 1 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Lights = {
		{ Name = "Core", Bone = "nucleus", Key = "GL", Color = ACID, Range = 18, Brightness = 3, Boost = 2.2 },
		{ Name = "Eyes", Bone = "jar", Key = "GL", Color = ACID, Range = 10, Brightness = 2, Boost = 2.2 },
		{
			Name = "Alarm",
			Bone = "core",
			Key = "GR",
			Color = ALARM,
			Range = 12,
			Brightness = 1.4,
			Blink = { Period = 40, On = 20, Low = 0.1 },
		},
	},

	Emitters = {
		-- always on
		CoreGlow = {
			Bone = "nucleus",
			Key = "GL",
			On = true,
			Props = {
				Rate = 10,
				Lifetime = NumberRange.new(0.9, 1.8),
				Speed = NumberRange.new(0.6, 1.6),
				Size = NumberSequence.new(0.22, 0),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(30, 30),
				Acceleration = Vector3.new(0, 4, 0),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		SlimeDrip = {
			Bone = "base",
			Offset = Vector3.new(0, 0.4, 0),
			On = true,
			Props = {
				Rate = 8,
				Lifetime = NumberRange.new(0.5, 1.1),
				Speed = NumberRange.new(0.4, 1.4),
				Size = NumberSequence.new(0.3, 0.14),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(120, 120),
				Acceleration = Vector3.new(0, -22, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.65),
			},
		},
		VentSteam = {
			Bone = "core",
			Offset = Vector3.new(0, 0.95, 0),
			On = true,
			Props = {
				Rate = 3,
				Lifetime = NumberRange.new(1.4, 2.4),
				Speed = NumberRange.new(0.5, 1.2),
				Size = NumberSequence.new(0.3, 0.9),
				Color = ColorSequence.new(STEAM),
				SpreadAngle = Vector2.new(24, 24),
				Acceleration = Vector3.new(0, 2, 0),
				LightEmission = 0.2,
				Transparency = NumberSequence.new(0.78, 1),
			},
		},
		HoseSpitA = hoseSpit("hose.A2"),
		HoseSpitB = hoseSpit("hose.B2"),
		HoseSpitC = hoseSpit("hose.C2"),
		HoseSpitD = hoseSpit("hose.D2"),

		-- held open by Windows
		PressureIntake = { -- the charge sucks everything back in (negative speed)
			Bone = "nucleus",
			Key = "GL",
			Props = {
				Rate = 55,
				Lifetime = NumberRange.new(0.3, 0.3),
				Speed = NumberRange.new(-13, -13),
				Size = NumberSequence.new(0.34, 0.04),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		AcidSpit = { -- the second attack: the attachment sits in the maw and points out of it
			Bone = "jar",
			Offset = Vector3.new(0, 0.12, -1.44),
			Orientation = Vector3.new(-75, 0, 0),
			Props = {
				Rate = 120,
				Lifetime = NumberRange.new(0.34, 0.46),
				Speed = NumberRange.new(38, 46),
				Size = NumberSequence.new(0.5, 0.22),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(5, 5),
				Drag = 0.4,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},

		-- one-shots
		ClubSplat = {
			Bone = "armB.H",
			Props = {
				Lifetime = NumberRange.new(0.35, 0.7),
				Speed = NumberRange.new(16, 24),
				Size = NumberSequence.new(0.42, 0.1),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(40, 40),
				RotSpeed = NumberRange.new(-120, 120),
				LightEmission = 0.6,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		GroundSlam = {
			Offset = Vector3.new(0, 0.2, 0),
			Props = {
				Lifetime = NumberRange.new(0.4, 0.8),
				Speed = NumberRange.new(20, 30),
				Size = NumberSequence.new(0.8, 0),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(90, 0),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		HitSpray = {
			Bone = "core",
			Props = {
				Lifetime = NumberRange.new(0.4, 0.9),
				Speed = NumberRange.new(9, 16),
				Size = NumberSequence.new(0.3, 0.08),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(85, 85),
				RotSpeed = NumberRange.new(-180, 180),
				Drag = 2,
				LightEmission = 0.6,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		VentBurst = {
			Bone = "nucleus",
			Key = "GL",
			Props = {
				Lifetime = NumberRange.new(0.6, 1.4),
				Speed = NumberRange.new(22, 34),
				Size = NumberSequence.new(0.55, 0),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		MeltPool = {
			Bone = "base",
			Props = {
				Lifetime = NumberRange.new(0.8, 1.6),
				Speed = NumberRange.new(10, 18),
				Size = NumberSequence.new(0.7, 0.2),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(90, 0),
				Drag = 3,
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		SlimeSplash = { -- the front tongues slap down to grip at the start of every crawl cycle
			Bone = "base",
			Offset = Vector3.new(0, 0.3, -2.6),
			Props = {
				Lifetime = NumberRange.new(0.3, 0.6),
				Speed = NumberRange.new(6, 10),
				Size = NumberSequence.new(0.3, 0.08),
				Color = ColorSequence.new(ACID),
				SpreadAngle = Vector2.new(60, 60),
				Acceleration = Vector3.new(0, -30, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Move = { [1] = { "SlimeSplash", 10 } },
		Charge = { [1] = { "SlimeSplash", 16 } },
		Attack = { [32] = { "ClubSplat", 34 }, [34] = { "GroundSlam", 46 } },
		Hit = { [3] = { "HitSpray", 24 } },
		Death = { [14] = { "HitSpray", 24 }, [70] = { "MeltPool", 60 } },
		Special = { [96] = { "VentBurst", 70 } },
	},

	-- clip -> emitter -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Charge = { Overdrive = { 0, 40 } },
		Attack2 = { AcidSpit = { 30, 44 }, Overdrive = { 22, 46 } },
		Special = { PressureIntake = { 76, 96 }, Overdrive = { 76, 100 } },
	},
}
