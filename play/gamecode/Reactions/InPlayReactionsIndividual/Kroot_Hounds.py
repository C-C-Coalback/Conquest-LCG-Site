async def kroot_hounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if game_update_string[1] == primary_player.get_number():
                if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Kroot Hounds":
                        primary_player.exhaust_given_pos(planet_pos, unit_pos)
                        self.queue_special_damage_begins_sound()
                        secondary_player.assign_damage_to_pos(og_pla, og_pos, 2, shadow_field_possible=True,
                                                              rickety_warbuggy=True)
                        self.delete_reaction()
