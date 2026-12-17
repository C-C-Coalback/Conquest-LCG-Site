async def fierce_purgator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos in reaction.misc_misc:
            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos)
            reaction.misc_misc_2.append((int(player_owning_card.number), planet_pos, unit_pos))
            reaction.misc_misc.remove(planet_pos)
            if not reaction.misc_misc:
                for i in range(len(reaction.misc_misc_2)):
                    current_num, current_pla, current_pos = reaction.misc_misc_2[i]
                    if current_num == 1:
                        self.queue_special_damage_begins_sound()
                        self.p1.assign_damage_to_pos(current_pla, current_pos, 1, context="Fierce Purgator",
                                                     rickety_warbuggy=True)
                    else:
                        self.queue_special_damage_begins_sound()
                        self.p2.assign_damage_to_pos(current_pla, current_pos, 1, context="Fierce Purgator",
                                                     rickety_warbuggy=True)
                reaction.misc_misc = None
                reaction.misc_misc_2 = None
                self.delete_reaction()
