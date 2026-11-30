-- DaguesAssassinConfig — how the pair of assassin's daggers is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second. A weapon: it has no gait, only its Idle loops.

local GLOW = Color3.fromRGB(13, 179, 58) -- the COMMON glow, 0DB33A
local HOT = Color3.fromRGB(150, 255, 170) -- the same green, hot
local DEEP = Color3.fromRGB(4, 46, 18) -- its dark twin, so the light reads on a lit map
local IRON = Color3.fromRGB(180, 186, 188)
local DUST = Color3.fromRGB(120, 112, 100)

return {
	Fades = { Idle = 0.25, Attack = 0.06, Attack2 = 0.06, Hit = 0.04, Death = 0.08, Spawn = 0.05 },
	Loops = { "Idle" },
	Locomotion = { Idle = "Idle", Move = "Idle", Fast = "Idle" },
	Death = { Clip = "Death", ExtinguishAt = 62, Fade = 1.2 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	-- few lights, well placed: one thread in the groove of each blade
	Lights = {
		{ Name = "GrooveR", Bone = "dague.R", Key = "GL", Color = GLOW, Range = 6, Brightness = 1.1, Boost = 2.4 },
		{ Name = "GrooveL", Bone = "dague.L", Key = "GL", Color = GLOW, Range = 6, Brightness = 1.1, Boost = 2.4 },
	},

	-- a thin hot ribbon and a wide soft one behind each blade while a strike is live
	Trails = {
		CutR = { Bone = "dague.R", Key = "GL", Props = {
			Color = ColorSequence.new(HOT, GLOW),
			Transparency = NumberSequence.new(0.15, 1),
			WidthScale = NumberSequence.new(1, 0),
			Lifetime = 0.1,
			LightEmission = 1,
		} },
		WakeR = { Bone = "dague.R", Key = "GL", Props = {
			Color = ColorSequence.new(GLOW, DEEP),
			Transparency = NumberSequence.new(0.55, 1),
			WidthScale = NumberSequence.new(2.4, 0),
			Lifetime = 0.28,
			LightEmission = 0.4,
		} },
		CutL = { Bone = "dague.L", Key = "GL", Props = {
			Color = ColorSequence.new(HOT, GLOW),
			Transparency = NumberSequence.new(0.15, 1),
			WidthScale = NumberSequence.new(1, 0),
			Lifetime = 0.1,
			LightEmission = 1,
		} },
	},

	Emitters = {
		-- at rest: almost nothing, a mote now and then off the right groove
		Mote = { Bone = "dague.R", Key = "GL", On = true, Props = {
			Rate = 1.5,
			Lifetime = NumberRange.new(0.9, 1.5),
			Speed = NumberRange.new(0.2, 0.6),
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.15, 0.1), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(GLOW),
			Acceleration = Vector3.new(0, 1.2, 0),
			Transparency = NumberSequence.new(0.2, 1),
		} },
		-- iron sparks: leave fast, brake hard
		SparksR = { Bone = "dague.R", Key = "GL", Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.2, 0.45),
			Speed = NumberRange.new(45, 65),
			Drag = 14,
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 0.14), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(HOT, IRON),
			SpreadAngle = Vector2.new(60, 60),
			Acceleration = Vector3.new(0, -18, 0),
		} },
		SparksL = { Bone = "dague.L", Key = "GL", Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.2, 0.45),
			Speed = NumberRange.new(40, 60),
			Drag = 14,
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 0.12), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(HOT, IRON),
			SpreadAngle = Vector2.new(60, 60),
			Acceleration = Vector3.new(0, -18, 0),
		} },
		-- the flash of a contact: big, gone in a blink, with its dark twin behind
		Flash = { Bone = "dague.R", Key = "GL", Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.06, 0.1),
			Speed = NumberRange.new(0, 0),
			Size = NumberSequence.new(1.6, 0.2),
			Color = ColorSequence.new(HOT),
			Transparency = NumberSequence.new(0.1, 1),
		} },
		FlashDark = { Bone = "dague.R", Key = "GL", Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.1, 0.16),
			Speed = NumberRange.new(0, 0),
			Size = NumberSequence.new(2.1, 0.4),
			Color = ColorSequence.new(DEEP),
			Transparency = NumberSequence.new(0.35, 1),
			LightEmission = 0,
		} },
		-- dull matter: what the floor gives back when a dagger meets it
		DustR = { Bone = "dague.R", Key = "GL", Offset = Vector3.new(0, -1.6, 0), Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.9, 1.8),
			Speed = NumberRange.new(1.5, 4),
			Drag = 4,
			Size = NumberSequence.new(0.3, 1.1),
			Color = ColorSequence.new(DUST),
			Transparency = NumberSequence.new(0.5, 1),
			SpreadAngle = Vector2.new(80, 80),
			Acceleration = Vector3.new(0, 1, 0),
			LightEmission = 0,
		} },
		DustL = { Bone = "dague.L", Props = {
			Rate = 0,
			Lifetime = NumberRange.new(0.8, 1.6),
			Speed = NumberRange.new(1.5, 3.5),
			Drag = 4,
			Size = NumberSequence.new(0.25, 0.9),
			Color = ColorSequence.new(DUST),
			Transparency = NumberSequence.new(0.5, 1),
			SpreadAngle = Vector2.new(85, 85),
			LightEmission = 0,
		} },
		-- the end: the green thread leaves the blades and climbs
		Leaving = { Bone = "dague.R", Key = "GL", Props = {
			Rate = 14,
			Lifetime = NumberRange.new(0.8, 1.3),
			Speed = NumberRange.new(1, 2.5),
			Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 0.22), NumberSequenceKeypoint.new(1, 0) }),
			Color = ColorSequence.new(HOT, GLOW),
			Acceleration = Vector3.new(0, 5, 0),
			Transparency = NumberSequence.new(0.1, 1),
		} },
	},

	-- clip -> frame -> { emitter, count }: each moment in layers that leave a few frames apart
	Shots = {
		Attack = { [20] = { "SparksR", 6 } },
		Attack2 = { [24] = { "SparksL", 5 }, [36] = { "SparksR", 7 } },
		Hit = { [1] = { "FlashDark", 1 }, [2] = { "Flash", 1 }, [4] = { "SparksR", 10 }, [5] = { "SparksL", 6 } },
		Death = {
			[42] = { "Flash", 1 }, -- the right dagger plants itself
			[44] = { "SparksR", 8 },
			[45] = { "SparksL", 5 }, -- the left one meets the floor
			[47] = { "DustR", 5 },
			[48] = { "DustL", 4 },
			[60] = { "DustL", 3 }, -- and comes down again after its bounce
		},
		Spawn = { [30] = { "SparksR", 4 }, [46] = { "SparksL", 4 }, [68] = { "FlashDark", 1 }, [69] = { "Flash", 1 }, [71] = { "SparksR", 9 } },
	},

	-- clip -> emitter or trail -> { first, last }
	Windows = {
		Attack = { CutR = { 14, 30 }, WakeR = { 16, 28 }, Overdrive = { 12, 26 } },
		Attack2 = { CutL = { 17, 29 }, CutR = { 28, 41 }, Overdrive = { 16, 38 } },
		Spawn = { CutR = { 0, 30 }, CutL = { 12, 46 } },
		Death = { CutR = { 4, 42 }, Leaving = { 62, 90 } },
	},
}
