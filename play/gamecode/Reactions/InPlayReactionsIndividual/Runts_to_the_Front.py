from ...Phases import CombatPhase

async def runts_to_the_front(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        _, current_planet, current_unit = self.last_defender_position
        if current_planet == planet_pos:
            if primary_player.get_ready_given_pos(planet_pos, unit_pos) and\
                    primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Runt"):
                primary_player.reset_aiming_reticle_in_play(current_planet, current_unit)
                self.may_move_defender = False
                print("Calling defender in the funny way")
                new_game_update_string = ["IN_PLAY", primary_player.get_number(), str(planet_pos), str(unit_pos)]
                await CombatPhase.update_game_event_combat_section(
                    self, secondary_player.name_player, new_game_update_string)
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target ready Runt units.")
