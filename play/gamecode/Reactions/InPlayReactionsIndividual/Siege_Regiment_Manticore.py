async def siege_regiment_manticore(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if abs(planet_pos - og_pla) == 1:
            if game_update_string[1] == secondary_player.number:
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                    self.queue_special_damage_begins_sound()
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 3)
                    self.delete_reaction()
