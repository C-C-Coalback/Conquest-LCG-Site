async def the_inevitable_decay(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if game_update_string[1] == secondary_player.get_number():
                unique_present = False
                for i in range(primary_player.count_units_at_planet(planet_pos)):
                    if primary_player.get_unique_given_pos(planet_pos, i):
                        unique_present = True
                if unique_present:
                    if secondary_player.get_card_given_pos(planet_pos, unit_pos).valid_kugath_nurgling_target or \
                            secondary_player.get_card_given_pos(planet_pos, unit_pos).just_entered_play:
                        secondary_player.exhaust_given_pos(planet_pos, unit_pos)
                        reaction.misc_target_planet = planet_pos
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        reaction.misc_counter = 2
                        reaction.chosen_first_card = True
        else:
            if planet_pos == reaction.misc_target_planet:
                if game_update_string[1] != secondary_player.get_number() or \
                        (planet_pos, unit_pos) != reaction.misc_target_unit:
                    if player_owning_card.get_damage_given_pos(planet_pos, unit_pos) > 0:
                        player_owning_card.remove_damage_from_pos(planet_pos, unit_pos, 1)
                        og_pla, og_pos = reaction.misc_target_unit
                        damage = secondary_player.get_damage_given_pos(og_pla, og_pos)
                        secondary_player.set_damage_given_pos(og_pla, og_pos, damage + 1)
                        reaction.misc_counter = reaction.misc_counter - 1
                        self.queue_special_damage_begins_sound()
                        if reaction.misc_counter < 1:
                            primary_player.drammask_nane_check()
                            self.delete_reaction()
