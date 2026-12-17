async def ardaci_strain_broodlord(self, name, game_update_string, primary_player, secondary_player, chosen_planet, reaction, current_reaction, num, planet_pos, unit_pos):
    planet_pos = self.reactions_needing_resolving[0].get_additional_reaction_info()
    if abs(chosen_planet - planet_pos) == 1:
        if not self.infested_planets[chosen_planet]:
            self.infest_planet(chosen_planet, primary_player)
            for i in range(len(primary_player.headquarters)):
                if primary_player.get_ability_given_pos(-2, i) == "Ardaci-strain Broodlord":
                    primary_player.set_once_per_phase_used_given_pos(-2, i, True)
            for i in range(7):
                for j in range(primary_player.count_units_at_planet(i)):
                    if primary_player.get_ability_given_pos(i, j) == "Ardaci-strain Broodlord":
                        primary_player.set_once_per_phase_used_given_pos(i, j, True)
            self.delete_reaction()
