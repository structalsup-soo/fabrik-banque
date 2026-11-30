-- HollowReaperConfig — how the Hollow Reaper is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local EMBER = Color3.fromRGB(255, 210, 74)
local STRAW = Color3.fromRGB(226, 192, 124)
local ASH = Color3.fromRGB(100, 24, 42)

return {
	Fades = {
		Idle = 0.3,
		Walk = 0.2,
		Run = 0.14,
		TurnL = 0.16,
		TurnR = 0.16,
		Attack = 0.08,
		Attack2 = 0.08,
		Hit = 0.05,
		Death = 0.1,
		Special = 0.12,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 48, Fade = 0.8 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Lights = {
		{ Name = "Eye", Bone = "head", Key = "GL", Color = EMBER, Range = 8, Brightness = 1.6 },
		{ Name = "LanternL", Bone = "pumpkin.L", Key = "GL", Color = EMBER, Range = 14, Brightness = 2.2, Boost = 2.2 },
		{ Name = "LanternR", Bone = "pumpkin.R", Key = "GL", Color = EMBER, Range = 14, Brightness = 2.2, Boost = 2.2 },
		{ Name = "Edge", Bone = "blade", Key = "GL", Color = EMBER, Range = 10, Brightness = 0.5, Boost = 5 },
	},

	-- the lit cutting edge leaves a ribbon while a strike is live
	Trails = {
		ScytheTrail = {
			Bone = "blade",
			Key = "GL",
			Props = {
				Color = ColorSequence.new(EMBER),
				Transparency = NumberSequence.new(0.1, 1),
				WidthScale = NumberSequence.new(1, 0),
				Lifetime = 0.25,
			},
		},
	},

	Emitters = {
		-- always on
		EmberDrift = {
			Bone = "head",
			Key = "GL",
			On = true,
			Props = {
				Rate = 6,
				Lifetime = NumberRange.new(0.8, 1.4),
				Speed = NumberRange.new(0.4, 1),
				Size = NumberSequence.new(0.18, 0),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(18, 18),
				Acceleration = Vector3.new(0, 3, 0),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		LanternWispL = {
			Bone = "pumpkin.L",
			Key = "GL",
			On = true,
			Props = {
				Rate = 4,
				Lifetime = NumberRange.new(1.2, 2),
				Speed = NumberRange.new(0.3, 0.8),
				Size = NumberSequence.new(0.25, 0.05),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(25, 25),
				Acceleration = Vector3.new(0, 2.5, 0),
				Transparency = NumberSequence.new(0.6, 1),
			},
		},
		LanternWispR = {
			Bone = "pumpkin.R",
			Key = "GL",
			On = true,
			Props = {
				Rate = 4,
				Lifetime = NumberRange.new(1.2, 2),
				Speed = NumberRange.new(0.3, 0.8),
				Size = NumberSequence.new(0.25, 0.05),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(25, 25),
				Acceleration = Vector3.new(0, 2.5, 0),
				Transparency = NumberSequence.new(0.6, 1),
			},
		},
		HandDrip = {
			Bone = "hand.R",
			Key = "GL",
			On = true,
			Props = {
				Rate = 3,
				Lifetime = NumberRange.new(0.6, 1),
				Speed = NumberRange.new(0.2, 0.5),
				Size = NumberSequence.new(0.12, 0),
				Color = ColorSequence.new(EMBER),
				Acceleration = Vector3.new(0, -6, 0),
				Drag = 1,
				Transparency = NumberSequence.new(0.25, 1),
			},
		},

		-- embers pulled INTO the chest while the special charges (negative speed)
		ChargeFunnel = {
			Bone = "torso",
			Key = "GL",
			Props = {
				Rate = 40,
				Lifetime = NumberRange.new(0.35, 0.35),
				Speed = NumberRange.new(-9, -9),
				Size = NumberSequence.new(0.3, 0.05),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},

		-- one-shots
		SlashBurst = {
			Bone = "blade",
			Key = "GL",
			Props = {
				Lifetime = NumberRange.new(0.25, 0.45),
				Speed = NumberRange.new(14, 20),
				Size = NumberSequence.new(0.4, 0),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(24, 24),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		StrawPuff = {
			Bone = "torso",
			Props = {
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(6, 10),
				Size = NumberSequence.new(0.22, 0.1),
				Color = ColorSequence.new(STRAW),
				SpreadAngle = Vector2.new(70, 70),
				RotSpeed = NumberRange.new(-120, 120),
				Drag = 2,
				LightEmission = 0.3,
				Transparency = NumberSequence.new(0, 1),
			},
		},
		EmberBlowout = {
			Bone = "head",
			Props = {
				Lifetime = NumberRange.new(0.8, 1.6),
				Speed = NumberRange.new(8, 14),
				Size = NumberSequence.new(0.3, 0),
				Color = ColorSequence.new(EMBER, ASH),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		-- a flat wave along the ground when the special lands
		ShockRing = {
			Offset = Vector3.new(0, 0.2, 0),
			Props = {
				Lifetime = NumberRange.new(0.4, 0.7),
				Speed = NumberRange.new(18, 26),
				Size = NumberSequence.new(0.6, 0),
				Color = ColorSequence.new(EMBER),
				SpreadAngle = Vector2.new(90, 0),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Attack = { [24] = { "SlashBurst", 28 } },
		Attack2 = { [25] = { "SlashBurst", 18 }, [37] = { "SlashBurst", 26 } }, -- the hook goes out, then rips home
		Hit = { [4] = { "StrawPuff", 16 } },
		Death = { [8] = { "StrawPuff", 16 }, [48] = { "EmberBlowout", 40 } },
		Special = { [100] = { "ShockRing", 60 } },
	},

	-- clip -> emitter or trail -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Attack = { ScytheTrail = { 20, 36 }, Overdrive = { 18, 36 } },
		Attack2 = { ScytheTrail = { 20, 46 }, Overdrive = { 20, 44 } },
		Special = { ScytheTrail = { 88, 108 }, ChargeFunnel = { 60, 88 }, Overdrive = { 60, 104 } },
	},
}
