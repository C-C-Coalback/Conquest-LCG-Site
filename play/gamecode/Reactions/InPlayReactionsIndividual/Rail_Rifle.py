async def rail_rifle(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == reaction.misc_target_planet:
            self.queue_special_damage_begins_sound()
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
            self.delete_reaction()
