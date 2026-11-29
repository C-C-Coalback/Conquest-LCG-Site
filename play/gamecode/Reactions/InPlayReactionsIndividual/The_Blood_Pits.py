async def the_blood_pits(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            if not secondary_player.check_for_warlord(planet_pos):
                already_present = False
                for i in range(len(reaction.misc_misc)):
                    if reaction.misc_misc[i][0] == planet_pos:
                        already_present = True
                if not already_present:
                    secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    reaction.misc_misc.append((planet_pos, unit_pos))
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "A warlord is present at that planet.")
