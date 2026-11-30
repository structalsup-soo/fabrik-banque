-- FaucheuseNoireConfig — the black reaper as a final boss (29 studs with her halo, 789 parts): a black aura
-- that never stops, a giant scythe, and three dead she raises and works like puppets. Read by MobKit.
-- She is one boss alone on screen: her standing particles (about 80 live) are above a common mob's budget.
-- Frames are the clips' own frames: 60 a second.

local VIOLET = Color3.fromRGB(185, 140, 255)
local VIOLET_HOT = Color3.fromRGB(220, 200, 255)
local VIOLET_DEEP = Color3.fromRGB(62, 42, 90)
local SMOKE = Color3.fromRGB(22, 20, 28)
local ASH = Color3.fromRGB(80, 76, 88)
local BONE = Color3.fromRGB(221, 213, 192)
local BLACK = Color3.fromRGB(4, 3, 6)
local EARTH = Color3.fromRGB(58, 50, 44)

-- one grave opening under a dead: earth thrown up, splinters of bone, a breath of black smoke
local function grave(bone)
	return {
		Bone = bone,
		Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.5, 1.1),
			Speed = NumberRange.new(18, 34),
			Drag = 5,
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 1.5), NumberSequenceKeypoint.new(1, 0.3) }),
			Color = ColorSequence.new(EARTH, SMOKE),
			SpreadAngle = Vector2.new(50, 50),
			Acceleration = Vector3.new(0, -24, 0),
			RotSpeed = NumberRange.new(-200, 200),
			LightEmission = 0,
		},
	}
end
local function splinters(bone)
	return {
		Bone = bone,
		Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.3, 0.6),
			Speed = NumberRange.new(40, 62),
			Drag = 13,
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 0.5), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(BONE, VIOLET),
			SpreadAngle = Vector2.new(70, 70),
			Acceleration = Vector3.new(0, -16, 0),
		},
	}
end
local function lick(bone)
	-- a black flame of her aura: slow dark tongues that climb and thin out
	return {
		Bone = bone,
		On = true,
		Props = {
			Rate = 5,
			Lifetime = NumberRange.new(1.0, 1.8),
			Speed = NumberRange.new(3, 6),
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.8), NumberSequenceKeypoint.new(0.3, 2.4), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(BLACK, VIOLET_DEEP),
			SpreadAngle = Vector2.new(12, 12),
			Acceleration = Vector3.new(0, 5, 0),
			RotSpeed = NumberRange.new(-90, 90),
			Transparency = NumberSequence.new(0.15, 1),
			LightEmission = 0,
		},
	}
end

return {
	Fades = {
		Idle = 0.3,
		Walk = 0.2,
		Run = 0.12,
		TurnL = 0.15,
		TurnR = 0.15,
		Attack = 0.08,
		Attack2 = 0.08,
		Hit = 0.05,
		Special = 0.12,
		Attack3 = 0.12,
		Special2 = 0.15,
		Death = 0.1,
		Spawn = 0,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 150, Fade = 1.0 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	-- a boss: a thin black line round the whole model
	Outline = { Color = Color3.new(0, 0, 0) },

	Lights = {
		{ Name = "Eyes", Bone = "skull", Key = "GL", Color = VIOLET, Range = 32, Brightness = 2.8, Boost = 2.4 },
		{ Name = "Edge", Bone = "blade", Key = "GE", Color = VIOLET_HOT, Range = 24, Brightness = 1.6, Boost = 2.2 },
		{ Name = "ScytheSkull", Bone = "scythe", Key = "GL", Color = VIOLET, Range = 12, Brightness = 1.2, Boost = 2.6 },
	},

	Emitters = {
		-- always on: HER AURA. A wide body of black smoke that wraps her from hem to crown and climbs,
		-- a darker heart behind it, six black flames standing round her, and soot falling off the halo
		AuraShade = {
			Bone = "spine",
			On = true,
			Props = {
				Rate = 12,
				Lifetime = NumberRange.new(1.6, 2.6),
				Speed = NumberRange.new(2, 5),
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 5), NumberSequenceKeypoint.new(0.4, 9), NumberSequenceKeypoint.new(1, 12) }),
				Color = ColorSequence.new(BLACK, SMOKE),
				SpreadAngle = Vector2.new(180, 180),
				Acceleration = Vector3.new(0, 3, 0),
				Drag = 1,
				RotSpeed = NumberRange.new(-40, 40),
				Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0.55), NumberSequenceKeypoint.new(1, 1) }),
				LightEmission = 0,
				ZOffset = -4,
			},
		},
		AuraRim = {
			Bone = "spine",
			On = true,
			Props = {
				Rate = 5,
				Lifetime = NumberRange.new(1.2, 2.0),
				Speed = NumberRange.new(6, 10),
				Drag = 2,
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.2, 0.7), NumberSequenceKeypoint.new(1, 0) }),
				Color = ColorSequence.new(VIOLET_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Acceleration = Vector3.new(0, 4, 0),
				Transparency = NumberSequence.new(0.3, 1),
				LightEmission = 0.3,
			},
		},
		AuraFlame1 = lick("aura.1"),
		AuraFlame2 = lick("aura.2"),
		AuraFlame3 = lick("aura.3"),
		AuraFlame4 = lick("aura.4"),
		AuraFlame5 = lick("aura.5"),
		AuraFlame6 = lick("aura.6"),
		HaloSoot = {
			Bone = "halo",
			On = true,
			Props = {
				Rate = 6,
				Lifetime = NumberRange.new(1.0, 1.8),
				Speed = NumberRange.new(0.5, 2),
				Size = NumberSequence.new(1.6, 0),
				Color = ColorSequence.new(BLACK),
				SpreadAngle = Vector2.new(180, 180),
				Acceleration = Vector3.new(0, -2, 0),
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},

		-- she commands the dead: smoke pours from her claw while she holds them; each grave throws up
		-- earth, then splinters of bone
		ClawSmoke = {
			Bone = "hand.L",
			Props = {
				Rate = 40,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(2, 6),
				Size = NumberSequence.new(1.6, 0),
				Color = ColorSequence.new(BLACK, VIOLET_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Acceleration = Vector3.new(0, -6, 0),
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},
		ClawGlint = {
			Bone = "hand.L",
			Props = {
				Rate = 14,
				Lifetime = NumberRange.new(0.25, 0.45),
				Speed = NumberRange.new(4, 9),
				Drag = 6,
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.15, 0.4), NumberSequenceKeypoint.new(1, 0) }),
				Color = ColorSequence.new(VIOLET_HOT, VIOLET),
				SpreadAngle = Vector2.new(180, 180),
			},
		},
		Grave1 = grave("mort.1"),
		Grave2 = grave("mort.2"),
		Grave3 = grave("mort.3"),
		Bones1 = splinters("mort.1"),
		Bones2 = splinters("mort.2"),
		Bones3 = splinters("mort.3"),
		-- the slam of the puppets: one flat violet blink, then a low wall of dust thrown forward
		SlamFlash = {
			Bone = "mort.2",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.06, 0.1),
				Speed = NumberRange.new(0, 0),
				Size = NumberSequence.new(20, 30),
				Color = ColorSequence.new(VIOLET),
				Transparency = NumberSequence.new(0.45, 1),
			},
		},
		SlamDust = {
			Bone = "mort.2",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(1.2, 2.4),
				Speed = NumberRange.new(14, 30),
				Drag = 4,
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 2.5), NumberSequenceKeypoint.new(1, 7) }),
				Color = ColorSequence.new(EARTH, ASH),
				SpreadAngle = Vector2.new(180, 14),
				Acceleration = Vector3.new(0, 1.5, 0),
				Transparency = NumberSequence.new(0.3, 1),
				LightEmission = 0,
			},
		},

		-- always on: a dark smoke that leaks from under the robe and creeps along the floor
		HemSmoke = {
			Bone = "pelvis",
			Offset = Vector3.new(0, -7.2, 0),
			On = true,
			Props = {
				Rate = 8,
				Lifetime = NumberRange.new(1.6, 2.8),
				Speed = NumberRange.new(1.2, 2.8),
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.8), NumberSequenceKeypoint.new(1, 4.6) }),
				Color = ColorSequence.new(SMOKE, VIOLET_DEEP),
				SpreadAngle = Vector2.new(180, 20),
				Acceleration = Vector3.new(0, 0.4, 0),
				Drag = 1.5,
				Transparency = NumberSequence.new(0.35, 1),
				LightEmission = 0,
			},
		},
		-- always on: two faint motes in the eye sockets
		EyeMotes = {
			Bone = "skull",
			Key = "GL",
			On = true,
			Props = {
				Rate = 3,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(0.2, 0.5),
				Size = NumberSequence.new(0.25, 0),
				Color = ColorSequence.new(VIOLET),
				Acceleration = Vector3.new(0, 1.2, 0),
				Transparency = NumberSequence.new(0.2, 1),
			},
		},

		-- always on: the black trail — smoke torn off the end of her train, lying low behind her
		TrainSmoke = {
			Bone = "train.3",
			On = true,
			Props = {
				Rate = 14,
				Lifetime = NumberRange.new(1.2, 2.2),
				Speed = NumberRange.new(0.5, 1.5),
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.8), NumberSequenceKeypoint.new(1, 4.8) }),
				Color = ColorSequence.new(Color3.fromRGB(8, 7, 10), SMOKE),
				SpreadAngle = Vector2.new(60, 20),
				Acceleration = Vector3.new(0, 0.3, 0),
				Drag = 1.2,
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},

		-- the two strikes: a dark wake behind the blade, cold sparks off its edge
		BladeWake = {
			Bone = "blade",
			Props = {
				Rate = 70,
				Lifetime = NumberRange.new(0.3, 0.6),
				Speed = NumberRange.new(0.5, 1.5),
				Size = NumberSequence.new(2.6, 0),
				Color = ColorSequence.new(SMOKE),
				Drag = 3,
				Transparency = NumberSequence.new(0.3, 1),
				LightEmission = 0,
			},
		},
		EdgeSparks = {
			Bone = "blade",
			Key = "GE",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.2, 0.45),
				Speed = NumberRange.new(45, 70),
				Drag = 14,
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 0.45), NumberSequenceKeypoint.new(1, 0) }),
				Color = ColorSequence.new(VIOLET_HOT, VIOLET),
				SpreadAngle = Vector2.new(40, 40),
			},
		},

		-- the special: smoke drawn in while the skulls circle, then a ring of smoke and skull-shaped puffs
		GatherSmoke = {
			Bone = "pelvis",
			Offset = Vector3.new(0, -2.7, 0),
			Props = {
				Rate = 45,
				Lifetime = NumberRange.new(0.6, 1.0),
				Speed = NumberRange.new(-16, -10),
				Size = NumberSequence.new(3.0, 0.6),
				Color = ColorSequence.new(SMOKE, VIOLET_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},
		RingSmoke = {
			Bone = "pelvis",
			Offset = Vector3.new(0, -6.6, 0),
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(1.2, 2.2),
				Speed = NumberRange.new(64, 84),
				Drag = 4,
				Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 2.6), NumberSequenceKeypoint.new(1, 6.8) }),
				Color = ColorSequence.new(SMOKE, ASH),
				SpreadAngle = Vector2.new(180, 6),
				Transparency = NumberSequence.new(0.15, 1),
				LightEmission = 0,
			},
		},
		RingFlash = {
			Bone = "pelvis",
			Offset = Vector3.new(0, -6.6, 0),
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.06, 0.12),
				Speed = NumberRange.new(0, 0),
				Size = NumberSequence.new(34, 44),
				Color = ColorSequence.new(VIOLET),
				Transparency = NumberSequence.new(0.4, 1),
			},
		},
		SkullWisps = {
			Bone = "pelvis",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.8, 1.4),
				Speed = NumberRange.new(20, 36),
				Drag = 3,
				Size = NumberSequence.new(1.3, 0),
				Color = ColorSequence.new(BONE, VIOLET),
				SpreadAngle = Vector2.new(180, 30),
				Acceleration = Vector3.new(0, 4, 0),
				Transparency = NumberSequence.new(0.1, 1),
			},
		},

		-- hit: shreds of black cloth
		Shreds = {
			Bone = "spine",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.5, 1.0),
				Speed = NumberRange.new(16, 28),
				Drag = 5,
				Size = NumberSequence.new(0.65, 0.2),
				Color = ColorSequence.new(SMOKE),
				SpreadAngle = Vector2.new(60, 60),
				Acceleration = Vector3.new(0, -6, 0),
				LightEmission = 0,
			},
		},

		-- death: the robe empties in a whirl of smoke, a violet light leaves the hood and climbs
		DeathSmoke = {
			Bone = "pelvis",
			Props = {
				Rate = 30,
				Lifetime = NumberRange.new(1.5, 2.6),
				Speed = NumberRange.new(4, 10),
				Size = NumberSequence.new(2.1, 5.5),
				Color = ColorSequence.new(SMOKE, ASH),
				SpreadAngle = Vector2.new(180, 60),
				Acceleration = Vector3.new(0, 1.5, 0),
				RotSpeed = NumberRange.new(-120, 120),
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},
		Soul = {
			Bone = "head",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(1.6, 2.2),
				Speed = NumberRange.new(12, 16),
				Size = NumberSequence.new(1.9, 0),
				Color = ColorSequence.new(VIOLET_HOT, VIOLET),
				SpreadAngle = Vector2.new(6, 6),
				Drag = 0.6,
				Transparency = NumberSequence.new(0, 1),
			},
		},

		-- arrival: a gust of smoke dragged behind her as she shoots in
		GustTrail = {
			Bone = "pelvis",
			Props = {
				Rate = 60,
				Lifetime = NumberRange.new(0.6, 1.2),
				Speed = NumberRange.new(2, 6),
				Size = NumberSequence.new(2.6, 5.0),
				Color = ColorSequence.new(SMOKE, VIOLET_DEEP),
				SpreadAngle = Vector2.new(50, 50),
				Drag = 2,
				Transparency = NumberSequence.new(0.25, 1),
				LightEmission = 0,
			},
		},
	},

	Trails = {
		EdgeHot = {
			Bone = "blade",
			Key = "GE",
			Props = {
				Lifetime = 0.1,
				Color = ColorSequence.new(VIOLET_HOT, VIOLET),
				WidthScale = NumberSequence.new(1, 0),
				Transparency = NumberSequence.new(0.1, 1),
				LightEmission = 1,
			},
		},
		EdgeSoft = {
			Bone = "blade",
			Key = "GE",
			Props = {
				Lifetime = 0.3,
				Color = ColorSequence.new(VIOLET_DEEP, SMOKE),
				WidthScale = NumberSequence.new(1.6, 0),
				Transparency = NumberSequence.new(0.4, 1),
				LightEmission = 0,
			},
		},
	},

	Shots = {
		Attack = { [28] = { "EdgeSparks", 24 } },
		Attack2 = { [36] = { "EdgeSparks", 16 }, [46] = { "EdgeSparks", 16 } },
		Attack3 = {
			[34] = { "Grave1", 22 }, [36] = { "Bones1", 12 },
			[45] = { "Grave2", 22 }, [47] = { "Bones2", 12 },
			[56] = { "Grave3", 22 }, [58] = { "Bones3", 12 },
			[86] = { "Grave1", 10 }, [90] = { "Grave2", 10 }, [94] = { "Grave3", 10 },
		},
		Special2 = {
			[32] = { "Grave1", 16 }, [37] = { "Grave2", 16 }, [42] = { "Grave3", 16 },
			[158] = { "SlamFlash", 1 },
			[159] = { "Bones1", 16 }, [160] = { "Bones2", 16 }, [161] = { "Bones3", 16 },
			[162] = { "SlamDust", 46 },
			[176] = { "Grave1", 8 }, [178] = { "Grave2", 8 }, [180] = { "Grave3", 8 },
		},
		Hit = { [2] = { "Shreds", 20 } },
		Special = { [100] = { "RingFlash", 1 }, [101] = { "RingSmoke", 70 }, [103] = { "SkullWisps", 30 } },
		Death = { [150] = { "Soul", 1 } },
	},
	Windows = {
		Attack = { BladeWake = { 24, 40 }, EdgeHot = { 24, 40 }, EdgeSoft = { 22, 42 } },
		Attack2 = { BladeWake = { 28, 54 }, EdgeHot = { 30, 52 }, EdgeSoft = { 28, 54 } },
		Attack3 = { ClawSmoke = { 8, 96 }, ClawGlint = { 30, 80 }, Overdrive = { 30, 80 } },
		Special2 = { ClawSmoke = { 10, 160 }, ClawGlint = { 30, 150 }, GatherSmoke = { 126, 150 }, Overdrive = { 126, 166 } },
		Special = { GatherSmoke = { 40, 98 }, Overdrive = { 60, 118 } },
		Death = { DeathSmoke = { 58, 140 } },
		Spawn = { GustTrail = { 0, 70 } },
	},
}
